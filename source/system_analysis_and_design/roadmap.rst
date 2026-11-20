.. _system-design-roadmap:

System Design Roadmap
=====================

.. figure:: assets/system-design-roadmap-topic-map.svg
   :alt: A comprehensive 4-phase, 20-stage engineering roadmap outlining prerequisites, computer and network fundamentals, core distributed concepts, scaling, storage, reliability, security, observability, a structured system design method, and graded real-world system designs.
   :align: center
   :width: 100%
   :class: topic-infographic

   A progressive 4-phase engineering roadmap from computer fundamentals to distributed real-world platforms.

Overview
--------

System design is the engineering discipline of architecting software systems
that satisfy functional requirements while scaling predictably, remaining highly
available under partial infrastructure failure, and staying maintainable over
years of operational growth.

Rather than memorizing arbitrary vendor products or trivia, this roadmap
provides an end-to-end, structured engineering curriculum organized into four
interconnected phases:

1. **Phase 1: Learn Fundamentals (Milestones 0–3)** — Foundational computer
   science, programming runtimes, OS memory hierarchy, networking protocols,
   and HTTP/REST contracts.
2. **Phase 2: Understand Core Concepts (Milestones 4–11)** — Relational and
   NoSQL storage, compute scaling, in-memory caching, object stores, content
   delivery networks, asynchronous message queues, data partitioning, and
   distributed consensus.
3. **Phase 3: Apply and Design for Production (Milestones 12–17)** —
   Fault tolerance, circuit breakers, security architecture, the three pillars
   of observability, microservices boundaries, cloud infrastructure tiers,
   and multi-region streaming.
4. **Phase 4: Practice and Master (Milestones 18–19)** — The repeatable 7-step
   system design framework alongside graded real-world practice
   designs spanning beginner, intermediate, and advanced production systems.

.. container:: start-here

   * **Learn Concepts**: Understand the physical constraints of CPU, memory,
     disk, and network latency.
   * **Understand Trade-offs**: Never adopt a technology without naming what
     you trade away (e.g., consistency vs. latency, operational simplicity vs. throughput).
   * **Practice Real Systems**: Deconstruct production systems into bounded
     components with calculated capacity targets.
   * **Communicate Design Decisions**: Lead technical architecture discussions with a
     structured, evidence-backed engineering methodology.

Core Engineering Principles
---------------------------

Every production architecture balances competing forces. Successful system
engineers follow four foundational rules:

1. **Principles Over Tools:** Technology stacks change; fundamental engineering
   constraints remain constant. A queue solves backpressure regardless of
   whether you deploy Kafka, RabbitMQ, or AWS SQS. Choose abstractions based on
   mathematical and architectural properties rather than vendor marketing.
2. **Always Evaluate Trade-offs:** There are no solutions in distributed systems,
   only trade-offs. Faster writes in asynchronous replication mean stale reads
   on replicas; strict serializability requires network coordination that increases
   p99 latency. Always state what you sacrifice when selecting an architecture.
3. **Design for Scale, Reliability, and Maintainability:** Scale is what happens
   when usage multiplies by 100x; reliability is how the system behaves when
   hardware, dependencies, or networks inevitably fail; maintainability is how
   easily new engineers can operate, debug, and evolve the codebase.
4. **Start Small, Iterate, and Measure:** Never build a 20-microservice cluster
   for a product that fits in a modular monolith on a single managed database.
   Benchmark actual bottlenecks with representative traffic before adding
   shards, distributed caches, or streaming pipelines.

---

Phase 1: Learn Fundamentals
---------------------------

.. figure:: assets/system-design-memory-and-request-flow.svg
   :alt: A side-by-side comparison illustrating computer memory hierarchy latency tiers from CPU L1 cache to RAM, NVMe, and network storage, juxtaposed with the complete browser-to-server request journey across DNS, TLS, reverse proxies, and socket worker threads.
   :align: center
   :width: 100%
   :class: topic-infographic

   Hardware latency tiers determine why caching in memory is orders of magnitude faster than disk and network I/O.

Milestone 0: Prerequisites
~~~~~~~~~~~~~~~~~~~~~~~~~~

Before designing distributed architectures, engineers must master the core
building blocks of software engineering:

* **Programming Proficiency:** Fluency in at least one modern language
  (e.g., Python, Go, Java, C++, TypeScript). Understand memory management,
  pointers/references, and runtime garbage collection trade-offs.
* **Object-Oriented & Modular Design:** Separation of concerns, interface
  contracts, loose coupling, and defensive error handling.
* **Concurrency Primitives:** Operating system threads, goroutines/coroutines,
  mutexes, atomic operations, read-write locks, deadlocks, and race condition
  debugging.
* **Data Structures & Algorithms:** Hash tables (average :math:`O(1)` lookup),
  B-Trees, self-balancing search trees (AVL, Red-Black), heaps/priority queues,
  graphs, and breadth/depth-first traversals.
* **Complexity Analysis:** Big-O notation for time and space complexity.
  Evaluate algorithm efficiency before attempting system-level scaling.

Milestone 1: Computer Fundamentals
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Distributed systems run on physical hardware. System architects must understand
the latency numbers every programmer should know:

.. list-table:: Latency Numbers and Human-Scale Equivalents
   :header-rows: 1
   :widths: 25 20 55

   * - Hardware Event
     - Typical Latency
     - Human Scale Equivalent (1 ns ≈ 1 s)
   * - CPU L1 Cache Reference
     - 0.5–1 ns
     - 1 second (picking up a paper on your desk)
   * - CPU L2 / L3 Cache Reference
     - 3–10 ns
     - 10 seconds (looking at a bookshelf behind you)
   * - Main Memory (RAM) Access
     - 50–100 ns
     - 1.5 minutes (walking down the hall)
   * - NVMe Flash SSD Random Read
     - 10–50 µs
     - 1.5 days (taking a train across the state)
   * - Rotational HDD Random Read
     - 1–10 ms
     - 1–3 months (taking a cruise ship around the world)
   * - Datacenter Network Round-Trip
     - 0.5–1 ms
     - 2 weeks (walking to a neighboring city)
   * - Transcontinental Network (NYC to London)
     - 60–80 ms
     - 2 years (flying around the globe repeatedly)

Key concepts to master:

* **Processes vs. Threads:** A process is an independent execution unit with its
  own isolated virtual memory address space. Threads within the same process share
  the same heap memory, file descriptors, and sockets, requiring thread-safe
  synchronization.
* **CPU Context Switching:** Switching between threads involves saving registers,
  flushing the translation lookaside buffer (TLB), and cache misses. High
  thread contention degrades CPU utilization.
* **CPU vs. GPU Compute:** CPUs excel at complex, branch-heavy sequential logic
  with low-latency caches; GPUs utilize thousands of smaller arithmetic logic
  units (ALUs) to process massive SIMD (Single Instruction, Multiple Data)
  workloads in parallel (e.g., matrix operations, machine learning inference,
  vector search).

Milestone 2: Networking Protocols
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every client request travels across public and private networks. Understanding
protocol layering is non-negotiable:

* **IP Addressing & Routing:** IPv4 (:math:`2^{32}` addresses, CIDR notation like
  ``/24``) vs. IPv6 (:math:`2^{128}` addresses). Network Address Translation
  (NAT) allows private subnet hosts to share a public IP.
* **DNS Resolution:** Hierarchical resolution starting from browser cache →
  OS stub resolver → recursive resolver (ISP/1.1.1.1) → root nameserver →
  TLD nameserver (``.com``) → authoritative nameserver.
* **TCP vs. UDP:**
  
  * **TCP (Transmission Control Protocol):** Connection-oriented, 3-way
    handshake (``SYN`` → ``SYN-ACK`` → ``ACK``), reliable delivery, packet
    reordering, flow control (sliding window), and congestion control. Used
    for HTTP/1.1, HTTP/2, database connections, and SSH.
  * **UDP (User Datagram Protocol):** Connectionless, zero handshake, minimal
    header overhead (8 bytes vs. 20+ bytes), no delivery guarantees. Used for
    DNS lookups, live audio/video streaming (WebRTC), gaming, and HTTP/3 (QUIC).
* **TLS 1.3 Handshake:** Establishes cryptographic forward secrecy with 1
  round-trip time (1-RTT). Negotiates cipher suites, exchanges Diffie-Hellman
  keys, validates X.509 certificates, and encrypts payload data.
* **OSI Model & Sockets:** Application Layer (Layer 7: HTTP, DNS), Transport
  Layer (Layer 4: TCP, UDP), Network Layer (Layer 3: IP), and Data Link Layer
  (Layer 2: Ethernet, MAC). Sockets represent OS-level file descriptors
  binding an IP and port.

For in-depth guides, see :doc:`OSI Model <../networking/osi_model>`,
:doc:`TCP/IP Protocols <../networking/tcp_ip>`, and
:doc:`The Server Request Lifecycle <../networking/server_request_lifecycle>`.

Milestone 3: Web & API Fundamentals
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern backends communicate through standardized API boundaries:

* **HTTP Methods & Semantics:** ``GET`` (safe, idempotent, cacheable),
  ``POST`` (non-idempotent, resource creation), ``PUT`` (idempotent, full
  replacement), ``PATCH`` (partial modification), ``DELETE`` (idempotent removal),
  and ``OPTIONS`` (CORS preflight checks).
* **Status Codes:** ``200 OK``, ``201 Created``, ``204 No Content``, ``301 Moved
  Permanently``, ``302 Found``, ``304 Not Modified``, ``400 Bad Request``,
  ``401 Unauthorized``, ``403 Forbidden``, ``404 Not Found``, ``409 Conflict``,
  ``429 Too Many Requests``, ``500 Internal Server Error``, ``502 Bad Gateway``,
  ``503 Service Unavailable``, and ``504 Gateway Timeout``.
* **REST API Best Practices:** Resource-oriented URIs (nouns, not verbs:
  ``/api/v1/orders``, not ``/createOrder``), predictable JSON schemas,
  ISO-8601 timestamps, and pagination (cursor-based for scale, offset-based
  for small datasets).
* **Idempotency Keys:** For critical mutations (e.g. credit card charges),
  clients send a unique UUID header (``Idempotency-Key: 7b84...``). The server
  checks an atomic database lock; duplicate requests return the cached original
  response rather than charging the card twice.
* **Alternative Protocols:**
  
  * **WebSockets:** Full-duplex persistent TCP connection over a single socket;
    essential for live chat, real-time dashboards, and collaborative documents.
  * **gRPC / Protocol Buffers:** Binary serialization over HTTP/2 with strict
    code-generated schemas; 5x–10x faster and more compact than JSON for
    internal service-to-service RPC calls.
  * **GraphQL:** Client-specified queries over HTTP ``POST``; eliminates
    over-fetching and under-fetching on complex mobile interfaces at the cost of
    complex caching and query complexity attacks.

See :doc:`REST API Design Patterns <../backend/rest_api_design_patterns>` and
:doc:`API Fundamentals <../backend/api>`.

---

Phase 2: Understand Core Concepts
---------------------------------

.. figure:: assets/system-design-distributed-data-and-messaging.svg
   :alt: A side-by-side architecture diagram contrasting database primary-replica replication and consistent hashing sharding on the left, with an asynchronous producer-consumer message queue pipeline featuring worker acknowledgements, retries, and dead-letter queue routing on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Distributed data scaling balances read replicas and consistent hash sharding, while asynchronous queues buffer traffic spikes.

Milestone 4: Databases (SQL vs. NoSQL)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Data storage is the backbone of any system. Choose paradigms based on access
patterns and consistency requirements:

.. list-table:: SQL vs. NoSQL Paradigms
   :header-rows: 1
   :widths: 20 40 40

   * - Paradigm
     - Core Strengths & Technologies
     - Best Suited Workloads
   * - Relational (SQL)
     - Strict schemas, ACID transactions, complex joins, secondary B-tree indexes. Examples: PostgreSQL, MySQL.
     - Financial ledgers, e-commerce checkouts, identity systems, core business domains.
   * - Key-Value
     - Sub-millisecond :math:`O(1)` memory lookups, simple GET/SET by key. Examples: Redis, Memcached, DynamoDB.
     - Session state, distributed locks, rate-limit counters, hot user profiles.
   * - Document
     - Flexible JSON/BSON documents, hierarchical nested data. Examples: MongoDB, Couchbase.
     - Content management systems (CMS), dynamic product catalogs, rapidly evolving schemas.
   * - Wide-Column
     - Massive linear write throughput, partitioned sparse tables. Examples: Apache Cassandra, ScyllaDB.
     - High-volume time-series, IoT telemetry, chat message history, append-only logs.
   * - Graph
     - Native node, edge, and property traversals without multi-table join penalties. Examples: Neo4j.
     - Social connection graphs, fraud detection rings, recommendation engines.

For relational design, indexing, and isolation levels, see :doc:`Database Models
<database>`, :doc:`SQL Concurrency & Transactions <../sql/transactions_and_concurrency>`,
and :ref:`SQL Query Patterns <sql-real-world-query-patterns>`.

Milestone 5: Scaling Compute & Stateless Tiers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When traffic increases beyond single-server capacity:

* **Vertical Scaling (Scale-Up):** Adding CPU cores, RAM, and NVMe drives to a
  single machine. Simple and zero architectural changes, but hits a hard
  physical cost and hardware ceiling with a single point of failure.
* **Horizontal Scaling (Scale-Out):** Distributing traffic across an elastic
  pool of independent, stateless machines behind a load balancer. Provides high
  availability and fault isolation.
* **Stateless Application Servers:** Ensure zero user session data or temporary
  files are stored on local instance disks. Push session tokens into Redis or
  signed JWTs, media into object storage (S3), and state into shared databases.
* **Load Balancing Algorithms:**
  
  * *Round Robin / Weighted Round Robin:* Sequentially rotates requests across
    servers with optional capacity weighting.
  * *Least Connections:* Routes to the instance currently serving the fewest
    active requests; ideal for long-lived transactions or WebSocket connections.
  * *IP Hash / Consistent Hashing:* Hashes the client IP to map requests to the
    same server (sticky routing, though stateless servers avoid this necessity).
* **Health Checks:** Load balancers continuously poll application endpoints
  (e.g., ``GET /healthz``). Nodes failing consecutive checks are automatically
  removed from the routing pool.

See :ref:`Compute Scaling Strategies <system-design-scaling-strategies>` and
:doc:`Load Balancing and Reverse Proxies <../networking/load_balancing>`.

Milestone 6: In-Memory Caching
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Caching eliminates repetitive, expensive database queries by keeping frequently
read data in RAM (:math:`< 1\text{ ms}` latency vs. :math:`15\text{ ms}` disk I/O):

* **Cache Invalidation is Hard:** If source data changes in the database, cached
  values become stale. Cache expiration (TTL - Time to Live) acts as a safety net.
* **Caching Strategies:**
  
  * *Cache-Aside (Lazy Loading):* The application reads from the cache. On a
    hit, it returns data immediately. On a miss, it reads the database, writes
    the result to cache with a TTL, and returns it. Safe against unread writes,
    but suffers initial miss latency.
  * *Write-Through:* The application writes to the cache, which synchronously
    updates the database before confirming success. Guarantees fresh reads at the
    cost of write latency.
  * *Write-Back (Write-Behind):* The application writes to cache, which
    acknowledges immediately and asynchronously flushes batches to the database.
    Ultra-low write latency, but risks data loss if the cache server crashes before
    flushing.
* **Eviction Policies:** When cache memory fills up, algorithms determine which
  keys to drop:
  
  * *LRU (Least Recently Used):* Evicts keys that have not been read for the
    longest duration (most common).
  * *LFU (Least Frequently Used):* Evicts keys with the lowest access count.
  * *FIFO (First In, First Out):* Evicts the oldest allocated key.
* **Cache Stampede (Thundering Herd):** Occurs when a popular key with heavy
  concurrency expires. Hundreds of simultaneous requests miss the cache and hit
  the database simultaneously. Mitigate using distributed mutex locks or
  probabilistic early recomputation (XFetch).

See :doc:`Caching Strategies & Patterns <caching>`.

Milestone 7: Object Storage
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Relational databases should store structured data and metadata, not binary files:

* **Object Storage vs. Filesystems:** Object stores (e.g., AWS S3, Cloudflare R2,
  Google Cloud Storage) organize files as immutable objects referenced by unique
  string keys inside buckets. They provide flat namespaces without directory-locking
  penalties, scaling horizontally to petabytes.
* **Pre-Signed URLs:** Clients request a short-lived cryptographically signed
  URL from the backend API, allowing the browser or mobile app to upload files
  directly to S3. This completely prevents multi-megabyte media uploads from
  consuming application server bandwidth and worker threads.
* **Multipart Uploads:** Large files (:math:`> 100\text{ MB}`) are broken into
  independent chunks (5 MB to 5 GB each) uploaded in parallel. Failed chunks are
  retried individually without restarting the entire transfer.

See :ref:`Object Storage Architecture <system-design-object-storage>` and
:doc:`AWS S3 Production Operations <../devops/aws/s3>`.

Milestone 8: Content Delivery Networks (CDNs)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A Content Delivery Network (CDN) is a globally distributed network of edge Point
of Presence (PoP) proxy servers located close to end users:

* **Edge Caching:** Static assets (images, CSS, JavaScript bundles, video segments)
  are cached at edge servers worldwide. A user in Tokyo retrieves assets from a
  Tokyo PoP in 10 ms instead of waiting 180 ms for a round-trip to an origin server
  in Virginia.
* **Anycast Routing:** Multiple physical edge servers share the exact same IP
  address; BGP routing directs the client's packets to the topologically closest
  network node.
* **Origin Shielding & Purging:** An intermediate caching tier between edge PoPs
  and the customer origin collapses requests to protect the backend from edge
  stampedes. Purging invalidates cache globally via API tags in seconds.

See :doc:`Content Delivery Networks <../networking/cdn>`.

Milestone 9: Asynchronous Processing & Message Queues
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Synchronous HTTP calls force callers to wait until all work completes. Placing
tasks on an asynchronous message broker decouples services, absorbs load bursts,
and guarantees eventual completion:

* **Message Broker Technologies:**
  
  * *Kafka:* Distributed, append-only, partitioned commit log. High throughput
    (millions of events/sec), consumer groups track their own offsets, retains
    events on disk for replay.
  * *RabbitMQ:* Traditional AMQP message broker with complex exchange routing
    (direct, fanout, topic, headers). Pushes messages to consumers; deletes them
    upon acknowledgement.
  * *AWS SQS / GCP Pub/Sub:* Fully managed serverless queues with automatic
    scaling, visibility timeouts, and built-in dead-letter queues.
* **Guaranteed Delivery & Reliability:**
  
  * *Acknowledgements (ACK):* Consumers acknowledge messages only after
    successfully completing processing and persisting state.
  * *Exponential Backoff with Jitter:* When downstream services fail, retries
    are spaced out exponentially with random jitter (:math:`t = \text{base} \times 2^{\text{attempt}} + \text{random}`)
    to avoid synchronous retry waves.
  * *Dead-Letter Queues (DLQ):* Poison pills (corrupted messages that crash
    workers repeatedly) are diverted to an isolated DLQ after :math:`N` failed
    retries, triggering alerts without blocking the queue.
  * *Idempotent Consumers:* In distributed networks, messages can be delivered
    more than once (at-least-once delivery). Workers must check a unique event ID
    in a database before executing side-effects.

See :doc:`Event-Driven Systems & Messaging <event_driven_systems>`.

Milestone 10: Distributed Systems (Replication & Sharding)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a dataset or throughput exceeds a single machine:

* **Data Replication:**
  
  * *Synchronous Replication:* Primary waits for replica confirmation before
    confirming writes to clients. Guarantees zero data loss (RPO = 0), but adds
    network latency and reduces write availability if a replica stalls.
  * *Asynchronous Replication:* Primary confirms writes immediately and pushes
    changes to replicas in the background. Ultra-low write latency, but replicas
    may lag behind, risking stale reads or lost updates on failover.
* **Database Sharding (Horizontal Partitioning):**
  Splits a database table across multiple separate database servers.
  
  * *Range-Based Sharding:* Splits by value ranges (e.g., User IDs 1–1,000,000 on
    Shard 1). Easy range queries, but sequential IDs cause hot-spotting on the
    latest shard.
  * *Hash-Based Sharding:* Uses a hash function: :math:`\text{shard} = \text{hash}(\text{key}) \pmod N`.
    Evenly distributes records, but rebalancing when adding a shard moves almost
    all data.
* **Consistent Hashing:**
  Maps both servers and keys to a continuous 360° circular hash ring
  (:math:`0` to :math:`2^{32}-1`). A key is assigned to the first server
  encountered moving clockwise.
  
  * Adding or removing a server only requires re-mapping :math:`k/N` keys
    (where :math:`k` is total keys and :math:`N` is server count).
  * *Virtual Nodes (vnodes):* Each physical server is assigned multiple points
    along the ring to prevent uneven data distribution and handle heterogeneous
    hardware capacities.

See :ref:`Database Sharding <system-design-sharding>`.

Milestone 11: Distributed Concepts (CAP & Consistency)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Distributed networks inevitably suffer packet delays and disconnected cables:

* **The CAP Theorem:** In any asynchronous network subject to partitions (P), a
  distributed data store can guarantee at most two of the three:
  
  * *Consistency (C):* Linearizable consistency; every read observes the latest
    acknowledged write or fails.
  * *Availability (A):* Every non-failing node returns a non-error response for
    every request (even if potentially stale).
  * *Partition Tolerance (P):* The system continues functioning despite network
    drops or delayed messages between nodes.
  
  Because network partitions are physical realities in real-world infrastructure,
  architects must choose how the system behaves during a network split: preserve
  strict correctness by rejecting writes (**CP**), or remain reachable by serving
  eventually consistent reads (**AP**).
* **The PACELC Theorem:** Extends CAP beyond failure states:
  
  * **If Partition (P):** Choose between Availability (A) and Consistency (C);
  * **Else (E - normal operation):** Choose between Latency (L) and Consistency (C).
  * Systems like DynamoDB allow configuring eventual reads (low latency) vs.
    strongly consistent reads (higher latency).
* **Consistency Models:**
  
  * *Strong (Linearizable):* Operations appear instantaneous in a single global
    timeline.
  * *Sequential / Causal:* Operations that are causally related appear in the
    same order to all observers; concurrent writes need no global order.
  * *Eventual Consistency:* If no new updates are made, all replicas eventually
    converge to the same value.
  * *Read-After-Write (Monotonic Read):* A user always observes their own
    just-submitted updates, even if other users see eventual consistency.

See :ref:`Consistency Models and CAP <system-design-consistency-models>`.

---

Phase 3: Apply and Design for Production
----------------------------------------

.. figure:: assets/system-design-reliability-and-cloud-infrastructure.svg
   :alt: An architectural infographic illustrating fault-tolerance resilience patterns such as circuit breakers and the three pillars of observability on the left, paired with a layered cloud infrastructure stack showing edge ingress, VPC subnets, auto-scaling compute, and private database tiers on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Production architectures isolate failure blast radiuses with circuit breakers, layered VPC subnets, and continuous observability.

Milestone 12: Reliability & Fault Tolerance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In distributed systems, components will fail continuously. High availability
requires software architectures that survive node and network outages:

* **Assume Failure is Normal:** Hard drives crash, memory bits flip, network
  switches reboot, and cloud availability zones experience power cuts. Design
  blast radiuses so one failure cannot bring down the entire platform.
* **Circuit Breaker Pattern:**
  Protects services from cascading failures when a downstream dependency stalls:
  
  * *Closed (Normal):* Requests pass through freely. The circuit monitors error
    rates and timeouts.
  * *Open (Tripped):* When failure rate crosses a threshold (e.g. 50% errors over
    10 seconds), the circuit trips open. Calls fail fast immediately without
    making network requests, returning cached fallbacks and saving worker threads.
  * *Half-Open (Testing):* After a cooldown timer (e.g. 30 seconds), the circuit
    admits a small percentage of probe requests. If they succeed, it resets to
    Closed; if they fail, it re-trips to Open.
* **Bulkhead Isolation:** Partitions thread pools, database connection pools,
  and worker queues so that one saturated feature (e.g. PDF generation) cannot
  exhaust resources needed by core checkout flows.
* **Disaster Recovery Metrics:**
  
  * *RPO (Recovery Point Objective):* Maximum acceptable data loss duration
    (e.g., 5 minutes of database transaction logs).
  * *RTO (Recovery Time Objective):* Maximum acceptable downtime to restore
    service (e.g., 30 minutes to spin up standby infrastructure).

See :ref:`Resilience Patterns <architecture-resilience-patterns>` and
:doc:`Backup and Recovery Operations <../devops/backup_recovery>`.

Milestone 13: Security Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Security must be designed into every boundary, not bolted on after release:

* **Authentication (AuthN):** Verifying identity:
  
  * Passwords hashed using memory-hard functions (Argon2id, bcrypt) with unique
    salts.
  * JSON Web Tokens (JWT) containing cryptographically signed claims; short-lived
    access tokens (15 minutes) paired with revocable refresh tokens stored in
    secure HTTP-only cookies.
  * OAuth 2.0 / OpenID Connect (OIDC) for delegated third-party authorization.
* **Authorization (AuthZ):** Enforcing permissions:
  
  * *RBAC (Role-Based Access Control):* Users have assigned roles (Admin, Editor,
    Viewer).
  * *ABAC (Attribute-Based Access Control):* Fine-grained policies evaluating
    user attributes, resource ownership, and request environment.
* **Encryption Standards:**
  
  * *In Transit:* TLS 1.3 with strict HSTS (HTTP Strict Transport Security).
  * *At Rest:* AES-256 for database block storage, S3 bucket encryption, and
    envelope encryption using Key Management Services (AWS KMS / HashiCorp Vault).
* **API Protection & Rate Limiting:**
  
  * Token bucket and leaky bucket algorithms prevent brute-force attacks and
    abusive API scrapers. Return ``429 Too Many Requests`` with a ``Retry-After``
    header.
  * Web Application Firewalls (WAF) filter SQL injection, cross-site scripting
    (XSS), and malicious request bodies at the edge.

See :doc:`Authentication & Identity Architecture <../authentication/index>` and
:ref:`Rate Limiting Algorithms <system-design-rate-limiting>`.

Milestone 14: Observability & Telemetry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You cannot fix what you cannot measure. Observability provides actionable
visibility into distributed systems through three core telemetry signals:

* **The Three Pillars:**
  
  1. **Metrics:** Aggregable numerical time-series data (CPU %, latency percentiles,
     error counts). Highly compact; evaluated by Prometheus and Datadog for
     alerts.
     
     * *RED Method (Request-Driven):* Rate (requests/sec), Errors (failed requests/sec),
       Duration (latency distribution: p50, p95, p99).
     * *USE Method (Resource-Driven):* Utilization (% busy), Saturation (queue depth),
       Errors (hardware/driver fault count).
  2. **Structured Logs:** Discrete JSON events containing timestamps, log level,
     message, user ID, and contextual attributes. Ingested into centralized
     indexing engines (OpenSearch, Loki).
  3. **Distributed Tracing:** As a request traverses dozens of microservices,
     an edge gateway assigns a unique ``Trace-ID`` and ``Span-ID`` injected into
     HTTP headers (W3C Trace Context). Distributed tracing tools (Jaeger, OpenTelemetry)
     visualize waterfalls showing exactly which service caused a 400 ms delay.
* **SRE Reliability Framework:**
  
  * *SLI (Service Level Indicator):* The quantitative metric measured (e.g.,
    successful HTTP requests divided by total requests).
  * *SLO (Service Level Objective):* The target agreed upon internally by
    engineering (e.g., 99.9% of requests succeed over rolling 30 days).
  * *SLA (Service Level Agreement):* The legal contract with clients specifying
    financial refunds or credits if SLOs are breached.
  * *Error Budget:* The inverse of the SLO (e.g. :math:`100\% - 99.9\% = 0.1\%`
    acceptable failure). If the error budget is exhausted, feature releases are
    frozen in favor of stability engineering.

See :doc:`Observability & SRE <../devops/observability>`.

Milestone 15: Microservices & Domain Boundaries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Microservices split an application into independently deployable domain services
owned by small autonomous teams:

* **Domain-Driven Design (DDD):** Align service boundaries around business
  capabilities and bounded contexts (e.g., Billing Service, Catalog Service,
  Inventory Service) rather than technical layers.
* **Database-per-Service:** Each microservice strictly owns its own private
  database. Other services must access data through published APIs or event
  streams; direct cross-database SQL queries are strictly prohibited.
* **API Gateway & Service Mesh:**
  
  * *API Gateway:* Single entry point for external clients; handles SSL
    termination, authentication, rate limiting, and request routing.
  * *Service Mesh (Envoy, Istio):* Sidecar proxies managing internal
    service-to-service communication, mutual TLS (mTLS), retries, and canary
    routing.
* **Distributed Transactions (Saga Pattern):**
  Distributed transactions cannot use traditional two-phase commit (2PC) at
  scale. Sagas coordinate a sequence of local transactions:
  
  * *Choreography:* Services publish events; other services listen and execute
    their local steps independently.
  * *Orchestration:* A centralized orchestrator sends command messages to each
    participant and manages compensations.
  * *Compensating Transactions:* If step 3 (Charging Card) fails, the saga
    executes compensating transactions to undo step 2 (Cancel Inventory Hold) and
    step 1 (Cancel Order).
* **Microservices Limitations:** A monolithic architecture is significantly
  easier to build, test, refactor, deploy, and debug. Do not adopt microservices
  until team coordination overhead exceeds monolithic build and deployment pain.

See :doc:`Microservices Architecture <microservices>` and
:ref:`Distributed Transactions & Sagas <architecture-distributed-transactions-and-sagas>`.

Milestone 16: Cloud Infrastructure Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern architectures leverage hyperscale cloud primitives (AWS, GCP, Azure):

* **Compute Hierarchy:**
  
  * *Virtual Machines (EC2 / Compute Engine):* Full operating system control,
    predictable cost for continuous steady-state workloads.
  * *Containers (Kubernetes / ECS / GKE):* Declarative packaging, rapid startup
    times, multi-tenant bin-packing, dynamic horizontal pod autoscaling.
  * *Serverless (AWS Lambda / Cloud Functions):* Zero infrastructure maintenance,
    instant scale-to-zero, pay strictly per millisecond of compute. Ideal for
    event-driven bursts.
* **Tiered VPC Network Security:**
  
  * *Public Subnet:* Contains internet-facing Application Load Balancers and NAT
    Gateways.
  * *Private Compute Subnet:* Houses Kubernetes worker nodes, backend application
    pods, and internal queues. Zero public IP addresses assigned.
  * *Isolated Database Subnet:* Strictly hosts database clusters (RDS Aurora)
    and Redis caches. Accessible only via Security Group rules from compute nodes.
* **Managed Services:** Prefer managed databases (Aurora, Cloud Spanner) and
  managed queues (SQS, EventBridge) to avoid operational toil of patching OS
  kernels and manual disk replication.

See :doc:`Virtualization and Containers <../devops/virtualization/index>` and
:doc:`Kubernetes Operations <../devops/kubernetes/index>`.

Milestone 17: Advanced Topics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For hyperscale systems operating at global scale:

* **Distributed Consensus Protocols:**
  Algorithms ensuring a cluster of machines agree on an ordered log of values
  despite node crashes and network delays:
  
  * *Raft & Paxos:* Elects a single leader via quorum majority vote
    (:math:`(N/2) + 1` nodes). Used in etcd, Consul, Apache Kafka (KRaft), and
    CockroachDB.
* **Stream Processing:**
  Continuous analysis of unbounded data streams (Apache Flink, Spark Streaming)
  using tumbling, hopping, or sliding event-time windows.
* **Event Sourcing & CQRS:**
  
  * *Event Sourcing:* State is not overwritten; all state mutations are stored
    as an immutable append-only log of domain events.
  * *CQRS (Command Query Responsibility Segregation):* Separates write models
    (optimized for domain validation and ACID rules) from read models
    (denormalized views stored in Elasticsearch or Redis for instant lookups).
* **Multi-Region Active-Active Deployments:**
  Running full application and database stacks across multiple geographic
  continents. Requires Conflict-Free Replicated Data Types (CRDTs) or global
  consensus to resolve concurrent cross-region updates.

See :ref:`CQRS and Event Sourcing <architecture-cqrs>` and
:doc:`Architecture Patterns <architecture_patterns>`.

---

Phase 4: Practice and Master
----------------------------

.. figure:: assets/system-design-method-and-practice.svg
   :alt: A structured visual guide presenting the system design methodology from requirements and capacity estimation to API design and trade-offs, alongside concrete graded practice system architectures from URL shorteners to real-time chat and distributed payment ledgers.
   :align: center
   :width: 100%
   :class: topic-infographic

   The system design framework grounds design decisions in requirements, scale, and failure modes across beginner, intermediate, and advanced archetypes.

.. legacy-anchor:: milestone-18-the-7-step-system-design-interview-method

Milestone 18: System Design Method
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use this sequence to connect architecture decisions to requirements, capacity,
and failure modes during design work and reviews:

.. legacy-anchor:: step-1-understand-requirements-scope-first-5-minutes

Step 1: Understand Requirements and Scope
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Never jump immediately into drawing boxes. Clarify ambiguous constraints:

* **Functional Requirements:** Identify the core user workflows and explicit
  scope exclusions.
* **Non-Functional Requirements:**
  
  * Availability target (e.g., 99.99% = 52 minutes downtime/year).
  * Latency constraints (e.g., p99 read latency :math:`< 50\text{ ms}`, write
    latency :math:`< 200\text{ ms}`).
  * Consistency requirements (strict ACID vs. eventual consistency).
  * Data retention and compliance requirements.

.. legacy-anchor:: step-2-estimate-scale-resource-footprint-5-minutes

Step 2: Estimate Scale and Resource Footprint
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Anchor design decisions with basic capacity calculations:

* **Daily Active Users (DAU):** Assume 100 million DAU.
* **Queries Per Second (QPS):**
  
  .. code-block:: text

     Average QPS = (100,000,000 users × 10 actions/day) / 86,400 seconds
                 ≈ 11,574 requests/sec
     Peak QPS    = Average QPS × 4 (burst factor)
                 ≈ 46,000 requests/sec

* **Storage Capacity (5-Year Horizon):**
  
  .. code-block:: text

     Daily Storage = 100M actions × 2 KB payload = 200 GB/day
     Annual Storage = 200 GB × 365 ≈ 73 TB/year
     5-Year Storage = 73 TB × 5 ≈ 365 TB (excluding indexes & replicas)

* **Network Bandwidth:** Calculate inbound and outbound bitrates to determine
  whether edge CDN termination is mandatory.

.. legacy-anchor:: step-3-define-api-contracts-data-schemas-58-minutes

Step 3: Define API Contracts & Data Schemas
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Draft concrete endpoint signatures and data models:

* Explicit HTTP verbs, paths, request bodies, and headers.
* Primary keys, foreign keys, index targets, and relational vs. NoSQL choices.

.. legacy-anchor:: step-4-draw-high-level-architecture-810-minutes

Step 4: Draw High-Level Architecture
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Sketch the complete request path:

* Client → DNS → CDN → Load Balancer → Stateless Application Cluster.
* Application → In-Memory Cache (Redis) → Primary Database.
* Large assets directed to Object Storage (S3).
* Heavy background work pushed to Message Queue (Kafka/SQS) → Worker Fleet.

.. legacy-anchor:: step-5-identify-bottlenecks-deep-dive-1012-minutes

Step 5: Identify Bottlenecks & Deep-Dive
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Identify single points of failure and scale limits:

* **Data Capacity:** Introduce sharding keys and consistent hashing rings
  when the workload exceeds one server.
* **Cache Stampedes:** Consider mutex locking and probabilistic early
  expiration.
* **Hot Keys:** Evaluate fan-out read models for high-demand records such as
  celebrity profiles.

.. legacy-anchor:: step-6-handle-failures-security-resilience-5-minutes

Step 6: Handle Failures, Security & Resilience
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Explain what happens when components die:

* Primary database failover and replica promotion.
* Circuit breaker behavior and graceful degradation (fallback cached responses).
* Rate limiting to prevent noisy neighbor and DDoS saturation.
* TLS termination, JWT verification, and encrypted backups.

.. legacy-anchor:: step-7-discuss-trade-offs-verification-final-5-minutes

Step 7: Discuss Trade-offs & Verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Summarize architectural decisions and verification strategies:

* Compare alternatives: PostgreSQL and MongoDB; Kafka and RabbitMQ.
* Detail telemetry: Define SLIs and alerts that indicate degraded service.
* Explain testing: Chaos testing, load testing, and failover runbooks.

Milestone 19: Graded Practice Designs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Progress through system design archetypes by difficulty tier:

Tier 1: Beginner Archetypes
^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **URL Shortener (e.g., TinyURL / Bitly):**
  
  * *Core Challenge:* Ultra-low latency redirects with massive read-to-write ratio (100:1).
  * *Key Technique:* Generate unique 7-character Base62 hashes
    (:math:`[a\text{-}zA\text{-}Z0\text{-}9]`; :math:`62^7 \approx 3.5\text{ trillion}` combinations).
    Use Redis cache-aside to serve 99% of redirects directly from memory with
    ``302 Found`` status codes.
* **Object / File Storage Service (e.g., Dropbox / Google Drive Basics):**
  
  * *Core Challenge:* Efficiently uploading and syncing multi-gigabyte files.
  * *Key Technique:* Chunk files into 4 MB blocks, compute SHA-256 hashes to
    deduplicate identical chunks, upload directly to S3 via pre-signed URLs, and
    store file metadata trees in PostgreSQL.
* **Collaborative To-do / Task Management System:**
  
  * *Core Challenge:* Multi-user concurrent updates to shared lists.
  * *Key Technique:* Optimistic concurrency control using version numbers
    (``UPDATE tasks SET status='done', version=version+1 WHERE id=10 AND version=2``).

Tier 2: Intermediate Archetypes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Real-Time Chat Platform (e.g., WhatsApp / Discord / Slack):**
  
  * *Core Challenge:* Maintaining millions of persistent connections with sub-100 ms message delivery.
  * *Key Technique:* Stateful WebSocket Gateway servers connected via Redis
    Pub/Sub cluster. Message routing maps user sessions to gateway instances;
    message history stored in wide-column storage (Cassandra/ScyllaDB) partitioned
    by ``conversation_id``.
* **Social Media Newsfeed (e.g., Instagram / X / Twitter):**
  
  * *Core Challenge:* Fan-out scaling for accounts with millions of followers.
  * *Key Technique:* Hybrid fan-out model:
    
    * *Fan-out-on-write (Push):* Regular users' posts are pushed directly to
      followers' pre-computed Redis timeline lists.
    * *Fan-out-on-read (Pull):* Celebrity users (millions of followers) do not
      fan out on write; their posts are merged dynamically into user timelines
      at read time to avoid queue saturation.
* **Video Streaming Platform (e.g., Netflix / YouTube):**
  
  * *Core Challenge:* High-definition video delivery across variable network bandwidths.
  * *Key Technique:* Asynchronous video ingestion pipeline transcode raw uploads
    into multiple bitrate resolutions (1080p, 720p, 480p) and chunk them into 2–6
    second segments using HLS (HTTP Live Streaming) or MPEG-DASH. Edge CDNs cache
    popular chunks close to viewers.

Tier 3: Advanced Archetypes
^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Distributed Financial Payment System (e.g., Stripe / PayPal):**
  
  * *Core Challenge:* Zero money creation or loss; strict ACID serializability under partial failures.
  * *Key Technique:*
    
    * Double-entry bookkeeping: every transaction consists of balanced credit
      and debit legs (:math:`\sum \text{Credits} = \sum \text{Debits}`).
    * Mandatory client idempotency keys enforced by unique database constraints.
    * Saga orchestration pattern with automated compensating transactions.
    * Outbox pattern combined with change-data-capture (Debezium) to ensure
      events are published if and only if the database transaction commits.
* **Large-Scale Distributed Message Broker (e.g., Kafka Architecture):**
  
  * *Core Challenge:* High-throughput append-only partitioned log with consumer groups.
  * *Key Technique:* Zero-copy network transfers (OS ``sendfile``), sequential
    disk writes avoiding seek penalties, partition leader election via Raft
    consensus, and consumer group offset tracking.
* **Web Crawler & Search Engine Indexer (e.g., Google Search):**
  
  * *Core Challenge:* Crawling billions of web pages while respecting robots.txt and duplicate content.
  * *Key Technique:* Distributed frontier queue with host-level politeness delays,
    Bloom filters to detect previously visited URLs, SimHash to detect duplicate
    document content, and distributed inverted indexes stored on MapReduce/Spark
    clusters.

For practice walkthroughs, see :doc:`System Design Practice Scenarios <backend_and_system_design_topics>`.

---

Essential Resources & Literature
--------------------------------

Continue mastering system design through canonical industry literature:

* **Designing Data-Intensive Applications (DDIA)** by *Martin Kleppmann* — The
  definitive foundational text on distributed systems, data models, encoding,
  replication, partitioning, transactions, consensus, and batch/stream processing.
* **System Design Interview – An Insider's Guide (Vols. 1 & 2)** by *Alex Xu* —
  Practical step-by-step architecture blueprints covering scale estimates, API
  contracts, and high-level architectural trade-offs.
* **Site Reliability Engineering (SRE)** by *Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy* (Google) —
  The foundational principles of running production systems at scale: SLOs,
  error budgets, incident management, and post-mortems.
* **High Scalability & Engineering Blogs:**
  
  * `Uber Engineering Blog <https://www.uber.com/blog/engineering/>`__
  * `Netflix TechBlog <https://netflixtechblog.com/>`__
  * `Discord Engineering Blog <https://discord.com/category/engineering>`__
  * `Stripe Engineering Blog <https://stripe.com/blog/engineering>`__
  * `Meta Engineering Blog <https://engineering.fb.com/>`__

Related Documentation
---------------------

* :doc:`System Design Foundations & Principles <system_design>`
* :doc:`Architecture Patterns (Monolith, Gateway, CQRS, Sagas) <architecture_patterns>`
* :doc:`Microservices Architecture & Communication <microservices>`
* :doc:`Event-Driven Systems & Streaming <event_driven_systems>`
* :doc:`Database Models, ACID & Indexing <database>`
* :doc:`In-Memory Caching Strategies <caching>`
* :doc:`System Design Practice Scenarios <backend_and_system_design_topics>`
* :doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`
* :doc:`Load Balancing & Reverse Proxies <../networking/load_balancing>`
* :doc:`Content Delivery Networks <../networking/cdn>`
* :doc:`Observability, Telemetry & SRE <../devops/observability>`
* :doc:`Backup, Disaster Recovery & RPO/RTO <../devops/backup_recovery>`
