.. _api-performance-and-async-workflows:

API Performance, Large Payloads, and Asynchronous Operations
============================================================

Overview
--------

Designing a functional endpoint contract is only half of production API
engineering. Under real concurrency, endpoints degrade when teams optimize
average latency instead of tail latency, trigger hidden N+1 queries, buffer
multi-megabyte uploads through application workers, or hold HTTP connections
open for multi-minute background jobs.

This guide covers tail-latency diagnostics, N+1 elimination across REST and
GraphQL, systematic latency optimization, scalable payload and upload flows,
asynchronous ``202 Accepted`` job workflows, and a production runbook for
triaging slow endpoints.

.. _api-tail-latency-p99:

Tail Latency (p99) vs. Average Latency
--------------------------------------

Arithmetic mean (average) latency masks severe degradation experienced by active
users because response times follow a heavily right-skewed distribution rather
than a symmetric bell curve.

- **Skewed Outliers:** If 99 requests complete in 20 ms and 1 request stalls for
  2,000 ms (due to garbage collection, a cache miss, lock contention, or a cold
  connection), the mean is ~39.8 ms—appearing healthy—while the **p99 latency**
  is 2,000 ms.
- **Fan-Out Amplification in Microservices:** When a single user-facing gateway
  request fans out in parallel to :math:`N` downstream services, the overall
  request waits for the *slowest* dependency. Even if each individual service has
  a 1% chance of hitting a slow tail (:math:`p99`), the probability that the
  composite request hits at least one slow tail grows rapidly:

  .. math::

     P(\text{at least one slow call}) = 1 - (0.99)^N

  With :math:`N = 10` parallel calls, nearly **9.6%** of user requests hit a p99
  outlier; with :math:`N = 50`, **39.5%** of user requests suffer tail latency.

Track **p50** (typical experience), **p95**, **p99**, and **p99.9** latency per
endpoint and status class using histograms (for example, Prometheus
``http_request_duration_seconds_bucket``), never relying solely on averages. For
physical latency hierarchies, see
:doc:`Latency, Throughput, and Bandwidth <../networking/latency_throughput_bandwidth>`.

.. _api-n-plus-one-problem:

Fixing the N+1 Problem in APIs
------------------------------

The **N+1 problem** happens whenever serving a collection of :math:`N` parent
items triggers 1 query for the parent list plus :math:`N` separate round-trips
for child records or downstream lookups. It occurs at three distinct layers:

.. list-table:: N+1 failure patterns and fixes across API layers
   :header-rows: 1
   :widths: 20 40 40

   * - Layer
     - How N+1 Occurs
     - Production Fix
   * - **ORM / REST Controllers**
     - Serializing a list of 50 orders triggers lazy-loaded queries for each
       order's ``customer`` or ``items`` inside the serializer loop.
     - Use eager loading (SQL ``JOIN FETCH`` / ``@EntityGraph`` in JPA,
       ``select_related`` / ``prefetch_related`` in Django, ``joinedload`` /
       ``selectinload`` in SQLAlchemy) and disable implicit lazy loading in API
       serializers.
   * - **GraphQL Resolvers**
     - Field resolvers execute independently per parent node in a list
       (resolving ``Post.author`` 50 times).
     - Wrap lookups in a request-scoped **DataLoader** that coalesces keys in
       one event-loop tick into a single ``WHERE id IN (...)`` batch query.
   * - **Client-to-API Chatty Calls**
     - A mobile screen fetches ``GET /orders`` and then fires 20 separate
       ``GET /products/{id}`` calls over cellular networks.
     - Provide a :ref:`Backend-for-Frontend (BFF) <architecture-bff>` or
       composite endpoint, support ``?include=...`` expansions, or offer batch
       lookup endpoints (``POST /products/batch``).

Detect N+1 regressions automatically during CI tests using query-count
assertions (such as ``assertNumQueries`` in Django or Hibernate statistics
counters) and APM trace span counts.

.. _api-latency-optimization:

Systematic API Latency Optimization
-----------------------------------

Reduce end-to-end API latency by targeting the largest contributors across the
network, application runtime, and storage layers:

1. **Reuse Connections and Modern Protocols:** Enable HTTP keep-alive, use
   :ref:`HTTP/2 or HTTP/3 <http-versions-comparison>` at the edge/gateway to
   multiplex requests without repeated TCP/TLS handshakes, and maintain bounded
   database/Redis connection pools inside backend workers.
2. **Cache at the Closest Valid Layer:** Apply
   :ref:`HTTP caching <http-caching-and-conditional-requests>` (``Cache-Control``,
   ``ETag``, ``304 Not Modified``) and CDN edge caching for public or
   cacheable reads; use Redis :doc:`cache-aside <../system_analysis_and_design/caching>`
   for expensive shared computations and database queries.
3. **Shrink Payloads Over the Wire:** Enable ``gzip`` or ``brotli`` (``br``)
   response compression, enforce strict cursor pagination caps, and support
   sparse fieldsets (``?fields=...``) so mobile clients do not download unused
   megabytes of JSON.
4. **Optimize Database Access Paths:** Eliminate N+1 queries, add covering or
   composite B-tree indexes matching filter and sort columns, avoid ``OFFSET``
   scans on deep pages, and route read-only analytics to read replicas when
   replication lag is acceptable.
5. **Parallelize Independent Downstream I/O:** When an endpoint must call two or
   three independent services (e.g., user profile, loyalty balance, and
   recommendations), execute them concurrently with bounded timeouts rather than
   sequentially.
6. **Move Heavy Work Off the Request Path:** Offload email delivery, PDF/video
   generation, and webhook fan-out to background queues using the
   ``202 Accepted`` pattern below.

.. _api-large-payloads-and-uploads:

Handling Large Payloads and File Uploads
----------------------------------------

Streaming multi-megabyte or gigabyte payloads directly through API application
servers ties up worker threads, exhausts memory buffers, and hits reverse-proxy
timeouts.

1. **Direct-to-Object-Storage Pre-Signed URLs (Recommended):**

   Instead of proxying file bytes through the backend API:

   a. Client requests an upload intent: ``POST /v1/uploads`` (declaring filename,
      MIME type, and expected byte size).
   b. Backend validates authorization, enforces quota/size limits, creates a
      pending metadata row, and returns a short-lived **pre-signed ``PUT`` URL**
      pointing directly to S3, GCS, or R2.
   c. Client uploads bytes directly to object storage.
   d. Client notifies ``POST /v1/uploads/{id}/complete`` (or object storage emits
      an event) so the backend verifies object size/checksum and schedules
      antivirus scanning or thumbnail transcoding asynchronously.

2. **Multipart and Resumable Chunked Uploads:** For files larger than 50–100 MB
   or unreliable mobile networks, split the file into fixed chunks (for example,
   5–16 MB each) using S3 Multipart Upload or the open **tus** resumable upload
   protocol. Clients upload chunks in parallel and retry only failed chunks
   without restarting the entire file.
3. **Streaming and Payload Limits:** When an API must accept payloads directly
   (such as bulk CSV ingestion or NDJSON streams), stream the request body
   incrementally rather than buffering the entire payload in memory, enforce hard
   content-length ceilings (returning ``413 Payload Too Large``), and support
   compressed request/response encoding (``Content-Encoding: gzip``).

.. _api-long-running-async-operations:

Designing APIs for Long-Running Operations
------------------------------------------

When an API operation takes longer than a typical synchronous HTTP budget (for
example, report generation, bulk imports, video transcoding, or ML batch
inference), return ``202 Accepted`` immediately and model the work as an
inspectable job resource:

1. **Submit Work (``POST``):**

   .. code-block:: http

      POST /v1/exports HTTP/1.1
      Content-Type: application/json
      Idempotency-Key: 6c9e8d2a-1f4b-4a8e-9b2c-3d4e5f6a7b8c

      { "format": "csv", "range": "2026-01-01..2026-10-31" }

   The server acknowledges acceptance immediately:

   .. code-block:: http

      HTTP/1.1 202 Accepted
      Location: /v1/jobs/job_01J9XM4A
      Retry-After: 5
      Content-Type: application/json

      {
        "job_id": "job_01J9XM4A",
        "status": "pending",
        "status_url": "/v1/jobs/job_01J9XM4A"
      }

2. **Poll Status (``GET /v1/jobs/{id}``):** Clients poll the ``Location`` URL
   respecting ``Retry-After``. Track an explicit state machine:
   ``pending`` → ``running`` (with optional ``progress_percent``) →
   ``succeeded`` (returning ``result_url`` or ``303 See Other``) or ``failed``
   (returning a structured error object).
3. **Avoid Polling When Real-Time Push Fits:** Offer optional **webhook**
   callbacks (``callback_url`` validated against :ref:`SSRF <web-security-ssrf>`) or an **SSE**
   progress stream so high-frequency clients do not waste polling requests.
4. **Support Cancellation and Expiration:** Allow ``DELETE /v1/jobs/{id}`` or
   ``POST /v1/jobs/{id}/cancel`` to abort queued or cancellable tasks, authorize
   every status read by tenant/user identity, and expire completed job records and
   temporary artifacts via a documented TTL.

.. _api-slow-endpoint-triage:

Production Runbook: Debugging a Slow API Endpoint
-------------------------------------------------

When an API endpoint suddenly degrades in production, follow a structured
triage sequence instead of guessing or blindly restarting pods:

1. **Scope the Symptom:**

   * Check whether latency rose across **all endpoints** (shared infrastructure:
     gateway, DNS, DB primary, Redis, network) or **one specific route** (code
     regression, query plan flip, hot key).
   * Compare **p50 vs. p99**: a rising p99 with stable p50 points to outliers
     (GC pauses, lock contention, occasional cache misses, or downstream retries),
     while a rising p50 affects every request.
   * Correlate the onset timestamp against recent **deployments, feature flags,
     config changes, or traffic spikes**.

2. **Trace the Request Waterfall:** Pull a slow request's ``X-Request-ID`` or
   OpenTelemetry ``trace_id`` in your APM/tracing backend (Jaeger, Datadog,
   Tempo) to isolate which span dominates time: gateway/TLS, application CPU,
   database queries, cache calls, or external HTTP dependencies.
3. **Inspect Common Bottlenecks by Layer:**

   * **Database:** Check active locks/blocked queries (``pg_stat_activity``),
     ``EXPLAIN (ANALYZE, BUFFERS)`` for sequential scans after data growth or
     stale planner statistics, N+1 query loops, or exhausted DB connection pools
     (requests waiting for a free pool slot).
   * **Cache:** Inspect Redis hit ratio, eviction spikes, hot keys saturating a
     single shard, or a cache stampede after a key expired.
   * **Runtime & Concurrency:** Check worker CPU saturation, thread-pool or
     async event-loop blocking (e.g., synchronous CPU/file I/O inside an async
     handler), memory pressure, and long stop-the-world GC pauses.
   * **Downstream Services:** Check whether a third-party API slowed down and
     missing timeouts or aggressive retries are amplifying thread exhaustion.

4. **Mitigate Before Root-Causing:** Roll back a bad deployment or feature flag,
   shed non-critical traffic, enable fallback/cached responses, or tune pool/rate
   limits to stabilize SLOs, then add a regression benchmark or query-count test
   once the root cause is fixed.

Related Topics
--------------

- :doc:`API Fundamentals and Integration <api>`
- :doc:`REST API Design Patterns <rest_api_design_patterns>`
- :doc:`Production API Design Case Studies <api_design_case_studies>`
- :doc:`HTTP Protocol Semantics <../networking/http>`
- :doc:`Caching Strategies and Architecture <../system_analysis_and_design/caching>`
- :doc:`Architecture Patterns <../system_analysis_and_design/architecture_patterns>`
- :doc:`Monitoring, Logging, and Observability <../devops/observability>`
