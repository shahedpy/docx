.. _system-design-rate-limiting:

Rate Limiting Architecture and Algorithms
=========================================

Overview
--------

Rate limiting controls the frequency and volume of requests a client or service
can execute within a defined time horizon. In modern distributed systems and
cloud architectures, rate limiting serves as a critical defense mechanism that
protects infrastructure from overload, mitigates malicious abuse and credential
stuffing, prevents denial-of-service (DoS) conditions, enforces multi-tenant
fair usage, and protects engineering teams from runaway cloud infrastructure bills.

Enforcing rate limits requires selecting an appropriate algorithm—such as Token
Bucket, Leaky Bucket, Fixed Window, or Sliding Window—and placing rate-limiting
checkpoints across the appropriate architecture tiers, from edge Web Application
Firewalls (WAF) down to API Gateways and shared distributed state stores such as
Redis.

.. figure:: assets/rate-limiting-topic-map.svg
   :alt: Comprehensive architectural topic map of rate limiting concepts, including defensive tiers at edge and gateway, token and leaky bucket algorithms, fixed and sliding window algorithms, and distributed Redis counter state with standard HTTP 429 response headers.
   :align: center

   Architectural map of rate limiting and traffic shaping concepts across perimeter tiers, algorithm implementations, and distributed state stores.

Prerequisites
-------------

Before implementing distributed rate limiting across production services, verify
that your architecture provides:

* An API Gateway, reverse proxy, or application middleware capable of intercepting
  incoming HTTP requests before expensive downstream execution.
* A shared, low-latency in-memory data store (such as a Redis Cluster or Amazon
  ElastiCache) accessible with sub-millisecond round-trip times from all application nodes.
* A deterministic client identification strategy (such as authenticated JWT user IDs,
  verified API keys, or trusted IP addresses from upstream proxies).
* Time synchronization across application servers and cache nodes using Network Time
  Protocol (NTP) to prevent window skew.

Why Rate Limiting: Threats and Defense Tiers
--------------------------------------------

Without rate limiting, any single client can dispatch an unbounded number of requests,
causing severe operational disruptions:

1. **Server Overload and Service Outages:** Unchecked requests saturate CPU, memory,
   thread pools, and database connection pools, crashing backend instances.
2. **API Abuse and Scraping:** Unauthenticated or automated bots scrape proprietary
   catalogs, perform brute-force credential stuffing, and exploit expensive search endpoints.
3. **Cascading Failures:** When one overloaded microservice slows down, upstream services
   exhaust their worker threads waiting for responses, leading to system-wide brownouts.
4. **Cloud Infrastructure Cost Shocks:** Serverless functions, autoscale worker groups,
   and managed database read units dynamically scale out to meet abusive traffic,
   multiplying billing costs.

.. figure:: assets/rate-limiting-defense-tiers.svg
   :alt: Visual architecture showing multi-tier rate limiting across CDN and Web Application Firewall, Load Balancer, and API Gateway backed by a distributed Redis counter store. Legitimate web and mobile requests pass to downstream microservices, while abusive bot traffic is short-circuited with HTTP 429 Too Many Requests.
   :align: center

   Multi-tier rate limiting topology separating edge volumetric filtering from application-level identity quotas.

Defense-in-Depth Placement
~~~~~~~~~~~~~~~~~~~~~~~~~~

A robust system does not rely on a single checkpoint. It enforces limits across three
distinct architectural tiers:

.. list-table:: Rate-limiting enforcement tiers
   :header-rows: 1
   :widths: 20 25 35 20

   * - Tier
     - Technologies
     - Inspection Scope
     - Typical Policy
   * - **Tier 1: Edge CDN / WAF**
     - Cloudflare, AWS CloudFront, Fastly, AWS WAF
     - Raw client IP, Autonomous System Number (ASN), TLS fingerprint, volumetric request rate
     - Drop volumetric DDoS floods and challenge suspicious bot traffic before traffic enters private networks.
   * - **Tier 2: Load Balancer**
     - Nginx (``limit_req_zone``), HAProxy, AWS ALB
     - IP address, concurrent TCP connections, protocol limits
     - Restrict maximum concurrent connections and burst rates per IP to prevent socket exhaustion.
   * - **Tier 3: API Gateway & App**
     - Envoy, Kong, Spring Cloud Gateway, Express / FastAPI
     - Authenticated User ID, API Key, subscription tier (Free vs. Enterprise), route path
     - Enforce business logic quotas, tenant fair-share agreements, and sensitive endpoint protections.

Bucket-Based Algorithms: Token Bucket and Leaky Bucket
------------------------------------------------------

Bucket algorithms model traffic handling using physical metaphors of liquid and
tokens. They are the industry standard for APIs that experience bursty or spiky
traffic.

.. figure:: assets/rate-limiting-bucket-algorithms.svg
   :alt: Visual comparison of Token Bucket and Leaky Bucket algorithms, contrasting burst-tolerant immediate execution against strict traffic-smoothing constant rate outflow.
   :align: center

   Comparison of Token Bucket (burst-tolerant immediate execution) versus Leaky Bucket (FIFO traffic smoothing).

Token Bucket Algorithm
~~~~~~~~~~~~~~~~~~~~~~

The **Token Bucket** algorithm maintains a bucket with a maximum capacity :math:`C`
of tokens. Tokens refill continuously at a steady rate of :math:`r` tokens per second.
When a request arrives:

1. The system computes how many tokens have accumulated since the last request
   based on elapsed time: :math:`\Delta \text{tokens} = \Delta t \times r`.
2. The bucket token count is updated: :math:`\text{tokens} = \min(C, \text{tokens} + \Delta \text{tokens})`.
3. If :math:`\text{tokens} \ge 1`, one token is consumed, and the request is allowed
   immediately with zero queuing delay.
4. If :math:`\text{tokens} < 1`, the request is rejected with ``429 Too Many Requests``.

.. tip::

   Token Bucket is used by Stripe, GitHub, AWS, and modern API Gateways because it
   permits legitimate clients to send brief, bursty requests (such as page loads that
   trigger 15 parallel API calls) without artificially inflating latency.

.. code-block:: javascript

   // Token Bucket implementation in Node.js with Redis Hashes
   async function allowTokenBucket(redis, clientId, capacity = 100, refillRatePerSec = 10) {
     const key = `rate:${clientId}:token`;
     const now = Date.now();

     const bucket = await redis.hgetall(key);
     let tokens = bucket.tokens !== undefined ? parseFloat(bucket.tokens) : capacity;
     let lastRefill = bucket.lastRefill !== undefined ? parseInt(bucket.lastRefill, 10) : now;

     // Calculate tokens generated during elapsed time
     const elapsedSeconds = (now - lastRefill) / 1000;
     tokens = Math.min(capacity, tokens + elapsedSeconds * refillRatePerSec);
     lastRefill = now;

     if (tokens >= 1) {
       tokens -= 1;
       await redis.hmset(key, { tokens: tokens.toFixed(2), lastRefill });
       await redis.expire(key, Math.ceil(capacity / refillRatePerSec) * 2);
       return { allowed: true, remaining: Math.floor(tokens) };
     }

     const retryAfter = Math.ceil((1 - tokens) / refillRatePerSec);
     return { allowed: false, remaining: 0, retryAfter };
   }

Leaky Bucket Algorithm
~~~~~~~~~~~~~~~~~~~~~~

The **Leaky Bucket** algorithm places incoming requests into a first-in, first-out
(FIFO) queue with a bounded capacity :math:`C`. Requests leak out from the bottom of
the bucket to backend services at a strict, constant rate :math:`r` (for example,
exactly 10 requests per second):

1. Incoming requests enter the buffer queue.
2. If the queue already contains :math:`C` requests, new requests overflow and are
   rejected immediately with ``429 Too Many Requests``.
3. A background worker or timer drains requests from the queue at rate :math:`r`,
   dispatching them to downstream processors.

.. important::

   Unlike Token Bucket, Leaky Bucket completely flattens bursts into a smooth line.
   However, this smoothing introduces queuing latency: bursty requests must wait in
   the queue before being serviced. It is best suited for protecting fragile downstream
   services (such as legacy databases or third-party payment gateways) that fail if
   concurrency exceeds a strict ceiling.

.. code-block:: javascript

   // Leaky Bucket virtual leak implementation in Node.js
   async function allowLeakyBucket(redis, clientId, capacity = 10, leakRatePerSec = 10) {
     const key = `rate:${clientId}:leaky`;
     const now = Date.now();

     const bucket = await redis.hgetall(key);
     let waterLevel = bucket.water !== undefined ? parseFloat(bucket.water) : 0;
     let lastLeak = bucket.lastLeak !== undefined ? parseInt(bucket.lastLeak, 10) : now;

     // Calculate how much water leaked out since last arrival
     const elapsedSeconds = (now - lastLeak) / 1000;
     waterLevel = Math.max(0, waterLevel - elapsedSeconds * leakRatePerSec);
     lastLeak = now;

     if (waterLevel + 1 > capacity) {
       return { allowed: false, retryAfter: Math.ceil((waterLevel + 1 - capacity) / leakRatePerSec) };
     }

     waterLevel += 1;
     await redis.hmset(key, { water: waterLevel.toFixed(2), lastLeak });
     await redis.expire(key, Math.ceil(capacity / leakRatePerSec) * 2);
     return { allowed: true, currentQueue: Math.ceil(waterLevel) };
   }

Algorithm Comparison: Bucket Models
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Token Bucket vs. Leaky Bucket
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Token Bucket
     - Leaky Bucket
   * - **Traffic Shape**
     - Allows bursts up to bucket capacity; limits long-term sustained average.
     - Smooths output into a rigid, uniform constant rate.
   * - **Latency Impact**
     - Zero queuing delay; requests process immediately if tokens exist.
     - Adds queuing latency as requests wait for bucket draining.
   * - **Drop Behavior**
     - Rejected when tokens = 0.
     - Rejected when queue reaches maximum buffer capacity :math:`C`.
   * - **Primary Use Case**
     - Public web APIs, REST endpoints, user interactive applications.
     - Downstream database writes, payment processing, bulk ingestion pipelines.

Window-Based Algorithms: Fixed Window and Sliding Window
--------------------------------------------------------

Window algorithms evaluate the number of requests arriving inside specific time frames
(such as per minute or per hour).

.. figure:: assets/rate-limiting-window-algorithms.svg
   :alt: Visual comparison of Fixed Window Counter highlighting the 2x boundary burst problem versus Sliding Window Log and Sliding Window Counter that smooth boundary spikes using moving intervals and weighted approximation.
   :align: center

   Comparative analysis of Fixed Window Counter boundary vulnerability versus Sliding Window smoothing.

Fixed Window Counter & The Boundary Spike Problem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Fixed Window** algorithm partitions time into discrete intervals (e.g.,
12:00:00–12:01:00, 12:01:00–12:02:00) and increments an integer counter for each
request. When the window expires, the counter resets to zero.

While implementation is minimal (using Redis ``INCR`` and ``EXPIRE``), Fixed Window
contains a severe structural vulnerability: **the 2x boundary burst**.

Consider a limit of 100 requests per minute:

* A client sends 100 requests at ``12:00:59`` (end of Window 1). All 100 are allowed.
* At ``12:01:00``, the window rolls over and the counter resets to zero.
* The client sends another 100 requests at ``12:01:01`` (beginning of Window 2). All 100 are allowed.
* **Result:** The service receives 200 requests within a 2-second interval—twice the
  permitted quota—which can crash backend databases.

.. code-block:: javascript

   // Fixed Window implementation in Node.js
   async function allowFixedWindow(redis, clientId, limit = 100, windowSeconds = 60) {
     const currentWindow = Math.floor(Date.now() / (windowSeconds * 1000));
     const key = `rate:${clientId}:${currentWindow}`;

     const count = await redis.incr(key);
     if (count === 1) {
       await redis.expire(key, windowSeconds);
     }

     if (count > limit) {
       return { allowed: false, remaining: 0 };
     }
     return { allowed: true, remaining: limit - count };
   }

Sliding Window Log
~~~~~~~~~~~~~~~~~~

The **Sliding Window Log** algorithm resolves the boundary burst by tracking every
request timestamp in a moving window :math:`[t - W, t]`, typically stored in a Redis
Sorted Set (ZSET):

1. Remove all timestamps older than the current window horizon using ``ZREMRANGEBYSCORE``.
2. Add the current request timestamp using ``ZADD``.
3. Count the remaining elements in the set with ``ZCARD``.
4. If :math:`\text{count} \le \text{limit}`, allow the request; otherwise reject it.

.. code-block:: javascript

   // Sliding Window Log implementation using Redis Sorted Sets
   async function allowSlidingLog(redis, clientId, limit = 100, windowSeconds = 60) {
     const key = `rate:${clientId}:log`;
     const now = Date.now();
     const windowMs = windowSeconds * 1000;
     const clearThreshold = now - windowMs;

     // Pipeline commands to minimize network round-trips
     const pipeline = redis.pipeline();
     pipeline.zremrangebyscore(key, 0, clearThreshold);
     pipeline.zadd(key, now, `${now}-${Math.random()}`);
     pipeline.zcard(key);
     pipeline.expire(key, windowSeconds + 1);

     const results = await pipeline.exec();
     const count = results[2][1];

     if (count > limit) {
       return { allowed: false, remaining: 0 };
     }
     return { allowed: true, remaining: limit - count };
   }

.. warning::

   While Sliding Window Log provides 100% mathematical precision across window boundaries,
   it stores every individual request timestamp. For a service handling 50,000 requests per
   second, Redis memory usage scales linearly with request volume (:math:`O(N)`), which can
   rapidly exhaust RAM.

Sliding Window Counter (Weighted Interpolation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Sliding Window Counter** combines the :math:`O(1)` memory efficiency of Fixed
Window with the boundary protection of Sliding Log. It maintains only two integer
counters: the **previous window** count and the **current window** count.

When a request arrives at elapsed ratio :math:`\alpha` through the current window:

.. math::

   \text{Estimated Requests} = \text{Current Count} + \left( \text{Previous Count} \times (1 - \alpha) \right)

**Concrete Example:**

* Window duration: 60 seconds. Limit: 100 requests.
* Previous window: 100 requests recorded.
* Current window: 30 requests recorded so far, at second 18 (:math:`\alpha = 18 / 60 = 0.30`).
* Weighted calculation: :math:`30 + 100 \times (1 - 0.30) = 30 + 70 = 100`.
* A 31st request arriving at second 18 evaluates to 101 requests and is rejected!

This heuristic assumes an even distribution of requests across the previous window.
In practice, it eliminates boundary spikes with over 99% accuracy while requiring only
two Redis keys per user. Cloudflare uses this algorithm to rate-limit millions of requests
per second globally.

.. code-block:: javascript

   // Sliding Window Counter implementation with Redis
   async function allowSlidingCounter(redis, clientId, limit = 100, windowSeconds = 60) {
     const now = Date.now();
     const currentWindowKey = Math.floor(now / (windowSeconds * 1000));
     const prevWindowKey = currentWindowKey - 1;

     const keyCurrent = `rate:${clientId}:${currentWindowKey}`;
     const keyPrev = `rate:${clientId}:${prevWindowKey}`;

     const [currentCountRaw, prevCountRaw] = await Promise.all([
       redis.get(keyCurrent),
       redis.get(keyPrev)
     ]);

     const currentCount = currentCountRaw ? parseInt(currentCountRaw, 10) : 0;
     const prevCount = prevCountRaw ? parseInt(prevCountRaw, 10) : 0;

     // Calculate elapsed ratio in the current window
     const windowStartMs = currentWindowKey * windowSeconds * 1000;
     const elapsedRatio = (now - windowStartMs) / (windowSeconds * 1000);
     const estimatedCount = currentCount + prevCount * (1 - elapsedRatio);

     if (estimatedCount >= limit) {
       return { allowed: false, remaining: 0 };
     }

     const pipeline = redis.pipeline();
     pipeline.incr(keyCurrent);
     pipeline.expire(keyCurrent, windowSeconds * 2);
     await pipeline.exec();

     return { allowed: true, remaining: Math.max(0, limit - Math.floor(estimatedCount) - 1) };
   }

Algorithm Comparison Summary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Comparison of all four core rate-limiting algorithms
   :header-rows: 1
   :widths: 20 20 20 20 20

   * - Algorithm
     - Memory / Key
     - Burst Handling
     - Boundary Safe?
     - Recommended Production Use
   * - **Token Bucket**
     - :math:`O(1)` (2 values)
     - Allows bursts up to :math:`C`
     - Yes (time elapsed)
     - REST APIs, Stripe, AWS, bursty clients.
   * - **Leaky Bucket**
     - :math:`O(1)` or :math:`O(C)`
     - Buffers and smooths
     - Yes (strict leak)
     - Downstream database and third-party protection.
   * - **Fixed Window**
     - :math:`O(1)` (1 integer)
     - Allows 2x burst at edge
     - **No (Boundary spike)**
     - Low-traffic internal tools, daily quotas.
   * - **Sliding Window Log**
     - :math:`O(N)` (all timestamps)
     - Strict window
     - Yes (exact)
     - Financial systems, zero-tolerance security APIs.
   * - **Sliding Counter**
     - :math:`O(1)` (2 integers)
     - Smooth interpolation
     - Yes (approximate)
     - Edge reverse proxies, Cloudflare, massive scale.

Distributed Rate Limiting with Redis & Atomic Synchronization
-------------------------------------------------------------

In a distributed production environment, incoming traffic is distributed by a Load
Balancer across multiple application servers.

.. figure:: assets/distributed-rate-limiting-redis.svg
   :alt: System design of distributed rate limiting across horizontally scaled application servers coordinated by a centralized Redis cluster executing atomic Lua scripts to eliminate race conditions.
   :align: center

   Distributed rate limiting with Redis cluster synchronization and HTTP 429 contract.

The Concurrency Race Condition
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If application servers perform separate read and write steps:

.. code-block:: text

   Time t0: App Server 1 reads counter for Client A -> value = 99
   Time t1: App Server 2 reads counter for Client A -> value = 99
   Time t2: App Server 1 increments counter -> value = 100 (ALLOWED)
   Time t3: App Server 2 increments counter -> value = 100 (ALLOWED)

Both servers evaluated the limit as valid, allowing 101 requests through when the
quota was 100. Under high concurrency, hundreds of requests can bypass quotas.

The Solution: Redis Lua Scripting
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Redis executes Lua scripts atomically on its single-threaded engine. By packaging
the check, increment, and expiration inside a Lua script (executed via ``EVALSHA``),
no other command can interleave:

.. code-block:: lua

   -- Atomic Token Bucket Lua Script for Redis
   -- KEYS[1]: Rate limit key (e.g., 'rate:user123')
   -- ARGV[1]: Bucket capacity (e.g., 100)
   -- ARGV[2]: Refill rate per millisecond (e.g., 0.01 for 10 tokens/sec)
   -- ARGV[3]: Current timestamp in milliseconds
   -- ARGV[4]: Requested tokens (usually 1)

   local key = KEYS[1]
   local capacity = tonumber(ARGV[1])
   local refill_rate = tonumber(ARGV[2])
   local now = tonumber(ARGV[3])
   local requested = tonumber(ARGV[4])

   local data = redis.call("HMGET", key, "tokens", "last_refill")
   local tokens = tonumber(data[1])
   local last_refill = tonumber(data[2])

   if not tokens then
     tokens = capacity
     last_refill = now
   else
     local elapsed = math.max(0, now - last_refill)
     tokens = math.min(capacity, tokens + (elapsed * refill_rate))
     last_refill = now
   end

   if tokens >= requested then
     tokens = tokens - requested
     redis.call("HMSET", key, "tokens", tokens, "last_refill", last_refill)
     redis.call("PEXPIRE", key, math.ceil((capacity / refill_rate) * 2))
     return {1, math.floor(tokens)} -- Allowed: 1, remaining tokens
   else
     local missing = requested - tokens
     local retry_after = math.ceil(missing / refill_rate / 1000)
     return {0, retry_after} -- Rejected: 0, retry_after seconds
   end

High Availability and Failure Policies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When integrating a shared store like Redis, design for network partitions and
cluster degradation:

* **Fail-Open Policy:** If the Redis cluster times out or becomes unreachable,
  the rate limiter logs an alert and allows the request through. This prioritizes
  user availability over strict enforcement. Used for core checkout, browsing, and
  read APIs.
* **Fail-Closed Policy:** If Redis is down, reject requests with HTTP 503 or 429.
  Used for high-cost operations, AI LLM generation endpoints, and financial transfers
  where an overload would crash the primary transactional database.
* **Local In-Memory Batching (Pre-fetching):** To prevent Redis network latency
  from bottlenecking high-throughput services, application servers pre-fetch token
  batches (e.g., 50 tokens at once) from Redis into local memory. The server fulfills
  requests from local memory, only hitting Redis when its local batch drops below a
  threshold. This reduces Redis operations by 95%.

HTTP Response Contract and Client Communication
-----------------------------------------------

When rate limiting clients, return clear machine-readable headers following
`RFC 9110 <https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after>`__ and
IETF RateLimit drafts:

Standard Response Headers
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: http

   HTTP/1.1 429 Too Many Requests
   Content-Type: application/json
   Retry-After: 30
   RateLimit-Limit: 100
   RateLimit-Remaining: 0
   RateLimit-Reset: 30

   {
     "error": "rate_limit_exceeded",
     "message": "Too many requests. Please retry after 30 seconds.",
     "retry_after_seconds": 30
   }

* ``Retry-After``: Informs the client how many seconds to pause before retrying.
* ``RateLimit-Limit``: The quota quota ceiling in the active window.
* ``RateLimit-Remaining``: Number of requests remaining in the current window.
* ``RateLimit-Reset``: Seconds remaining until the quota resets to full capacity.

Client-Side Exponential Backoff with Full Jitter
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Well-behaved clients must inspect HTTP 429 responses and back off rather than
retrying in a tight loop. Adding random jitter avoids the **thundering herd problem**
where hundreds of clients retry at the exact same millisecond:

.. code-block:: python

   import random
   import time
   import requests

   def fetch_with_backoff(url, max_retries=5, base_delay=1.0, max_delay=32.0):
       """Dispatches an HTTP request with exponential backoff and full jitter."""
       for attempt in range(max_retries):
           response = requests.get(url)

           if response.status_code != 429:
               return response

           # Check for explicit server Retry-After header
           retry_after = response.headers.get("Retry-After")
           if retry_after and retry_after.isdigit():
               sleep_time = float(retry_after)
           else:
               # Exponential backoff with full jitter formula
               ceiling = min(max_delay, base_delay * (2 ** attempt))
               sleep_time = random.uniform(0, ceiling)

           time.sleep(sleep_time)

       raise RuntimeError(f"Request failed after {max_retries} retries due to rate limits.")

Verification and Testing
------------------------

Verify that your rate-limiting configuration behaves as expected under load:

1. **Verify Rejection Status:** Send requests above the configured limit using ``curl``:

   .. code-block:: bash

      for i in {1..105}; do
        curl -s -o /dev/null -w "%{http_code}\n" https://api.example.com/v1/resource
      done | sort | uniq -c

   *Expected Output:* ``100 200`` and ``5 429``.

2. **Verify Header Output:** Inspect the ``Retry-After`` and ``RateLimit-*`` headers on rejected responses:

   .. code-block:: bash

      curl -i https://api.example.com/v1/resource

3. **Verify Boundary Behavior:** Use a benchmarking tool such as `k6` to test window boundary transitions
   and verify that bursts across minute boundaries do not exceed the permitted ceiling.

Troubleshooting
---------------

.. list-table:: Common rate-limiting issues and remedies
   :header-rows: 1
   :widths: 25 35 40

   * - Issue
     - Cause
     - Solution
   * - **All users behind NAT throttled together**
     - Rate limiter identifies clients solely by remote IP address.
     - Switch identification to authenticated User ID, API Key, or Session Token. For unauthenticated traffic, combine IP with User-Agent fingerprinting.
   * - **Client spoofing IP via headers**
     - Application blindly trusts the incoming ``X-Forwarded-For`` header.
     - Configure the reverse proxy to strip untrusted headers, and only accept ``X-Forwarded-For`` from verified upstream load balancers.
   * - **Redis hot-key saturation**
     - Millions of requests targeting a single celebrity user or bot IP bottleneck one Redis shard.
     - Use client-side local memory caching (pre-fetching token batches) or shard the key using hash suffixes (e.g., ``rate:user123:{1..4}``).
   * - **Window boundary spike exceeds quota**
     - System uses Fixed Window counter instead of sliding algorithm.
     - Migrate to Sliding Window Counter (weighted interpolation) or Token Bucket.

Related Topics
--------------

- :doc:`caching` — In-memory caching strategies, cache-aside, and stampede protection.
- :doc:`redis` — Redis data structures, sorted sets, and cluster topologies.
- :doc:`../backend/rest_api_design_patterns` — Standard HTTP status codes, headers, and API design.
- :doc:`../networking/load_balancing` — Traffic routing, TLS termination, and reverse proxy throttling.
- :doc:`../devops/nginx/index` — Configuring Nginx ``limit_req`` and ``limit_conn`` modules.
