Caching Strategies and Architecture
===================================

Caching stores data that is expensive or slow to compute in high-speed,
temporary storage so future requests return faster. In distributed systems,
caching is a primary mechanism for reducing read latency, absorbing traffic
spikes, and shielding persistent databases from excessive load.

.. _backend-cache:

Cache Basics
------------

A cache holds a reusable copy of data or a computed result. The authoritative
source still owns the original data. Reusing a copy can cut response time,
bandwidth, or upstream work. The benefit depends on how often the same data is
requested and how long a copy remains safe to serve.

Storage Hierarchy and Latency
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In modern architectures, latency varies dramatically across storage tiers:

- **CPU L1/L2/L3 Caches:** 1 ns to 20 ns
- **Main Memory (RAM):** 50 ns to 100 ns
- **Local NVMe SSD:** 10 µs to 100 µs
- **In-Memory Network Cache (Redis/Memcached):** 0.5 ms to 2 ms
- **Relational Database (Indexed SSD Query):** 5 ms to 50 ms
- **Unindexed Database Query or Cross-Region API Call:** 100 ms to 2000+ ms

Caches eliminate the need to repeatedly traverse disk I/O and network boundaries
for data that has already been computed or fetched.

Caching Layers Across the Stack
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Choose a cache by the work a hit can skip. A DNS lookup may happen before an
HTTP request, and an object download may go from a CDN directly to a bucket
without reaching the application.

.. list-table::
   :header-rows: 1
   :widths: 32 36 32

   * - Cache
     - Stored copy
     - Work a hit skips
   * - :ref:`DNS <dns-caching-layers>`
     - DNS records and negative answers at the client or resolver
     - Repeat DNS lookups upstream
   * - :ref:`Browser <http-browser-cache>`
     - HTTP responses, such as HTML, scripts, styles, fonts, and images
     - The HTTP round trip when a fresh copy can be reused
   * - :ref:`CDN <cdn-delivery-lifecycle>`
     - Eligible HTTP responses at geographically distributed edges
     - A request to the origin
   * - :doc:`Reverse proxy </devops/nginx/caching>`
     - Eligible HTTP responses at the gateway or origin-facing proxy
     - Work by upstream application servers
   * - :ref:`Application <caching-application-cache>`
     - Records, API data, rendered fragments, or computed values
     - The database query, dependency call, or computation that produced the value
   * - :ref:`Database <database-buffer-pool>`
     - Table and index pages in engine-managed memory
     - Reading those pages into the database buffer pool
   * - :ref:`Object delivery <object-storage-caching>`
     - File bytes at a CDN or delivery proxy in front of a bucket
     - The origin object read or transfer to the edge

.. legacy-anchor:: when-to-cache

Caching Use Cases
~~~~~~~~~~~~~~~~~

Apply caching when data satisfies these criteria:

- **High Read-to-Write Ratio:** Data is read frequently and modified infrequently
  (e.g., product catalogs, user profiles, configuration flags).
- **Computationally Expensive:** Computing the value requires complex joins, aggregations,
  or external API calls.
- **Tolerant of Bounded Staleness:** The application domain allows an eventual
  consistency delay of seconds or minutes.

.. legacy-anchor:: when-to-avoid-caching

Caching Limitations
~~~~~~~~~~~~~~~~~~~

Avoid caching under the following conditions:

- **Strict ACID Transactional Requirements:** Financial ledgers, stock trading, and
  inventory checkout locks require real-time absolute consistency from the primary store.
- **Low Reuse / Write-Heavy Data:** Caching write-once data (such as ephemeral logging or
  one-time tokens) pollutes memory without generating cache hits.
- **High-Velocity Mutations:** If data mutates faster than it is read, cache invalidation
  overhead exceeds the compute cost of querying the database directly.

.. _backend-cache-miss:

Cache Hits, Misses, and Performance Metrics
-------------------------------------------

Cache efficiency is evaluated by how effectively requests are satisfied by the fast
storage layer.

Definitions
~~~~~~~~~~~

- **Cache Hit:** The requested key exists in the cache and has not expired. The cached
  value is returned immediately with low latency.
- **Cache Miss:** The cache has no usable matching entry. The lookup can go to
  the next layer or the authoritative source. It can then populate the cache
  when the response is eligible.

Hit Ratio
~~~~~~~~~

The **Cache Hit Ratio** measures the percentage of total requests satisfied by the cache:

.. math::

   \text{Hit Ratio} = \frac{\text{Hits}}{\text{Hits} + \text{Misses}}

Set a target from the workload's reuse patterns and the upstream work a hit
saves. A declining hit ratio can indicate memory pressure, early expiration,
or a change in which keys receive traffic.

Core Operational Metrics
~~~~~~~~~~~~~~~~~~~~~~~~

Monitor these indicators continuously:

.. list-table:: Vital Cache Metrics
   :header-rows: 1
   :widths: 25 35 40

   * - Metric
     - What It Measures
     - Operational Diagnosis
   * - **Hit Ratio**
     - Percentage of lookups satisfied by cache.
     - Sudden drops indicate mass expiration, key deployment changes, or capacity limits.
   * - **Miss Latency**
     - Time required to query database on a miss.
     - Spikes indicate database contention or missing database indexes.
   * - **Eviction Rate**
     - Number of keys discarded due to memory exhaustion.
     - High rates mean ``maxmemory`` is too small or TTLs are unnecessarily long.
   * - **Memory Fragmentation**
     - Ratio of allocated operating-system memory to data size.
     - Values above 1.5 indicate fragmented memory requiring defragmentation.

.. _caching-read-write-policies:

Cache Population and Read/Write Strategies
------------------------------------------

The interaction between the application, the cache, and the persistent database
determines latency, data freshness, and resilience.

.. _caching-cache-aside:

Cache-Aside (Lazy Loading)
~~~~~~~~~~~~~~~~~~~~~~~~~~

In the cache-aside pattern, the application orchestrates data movement directly.
The cache does not interact with the database.

.. figure:: assets/caching-topic-map.svg
   :alt: An application first looks up a key in cache. A hit returns the value. A miss causes the
         application to query the source database, store the result in cache with a TTL, and return
         it. The cache does not directly query the database.
   :align: center
   :width: 100%
   :class: topic-infographic

   Cache-aside read path: The application inspects the cache and reloads missing values from the database.

**Read Flow:**

1. Application checks the cache for key ``K``.
2. **On Hit:** Return value immediately to the client.
3. **On Miss:**

   a. Query the authoritative database for ``K``.
   b. Store the returned record in the cache with a predefined TTL.
   c. Return the record to the client.

**Advantages:**

- **Resilience:** A cache failure degrades performance to database latency but does
  not cause complete application outage.
- **Lazy Population:** Only requested data occupies cache memory; unread rows never consume RAM.
- **Data Model Freedom:** Stored cache objects can be transformed, deserialized, or
  aggregated structures independent of table schemas.

**Disadvantages:**

- **Cold Miss Latency:** Initial requests incur a three-step round trip (cache lookup,
  database query, cache write).
- **Stale Data Window:** If the underlying database record changes without invalidating
  the cache, reads return stale values until the TTL expires.

Read-Through
~~~~~~~~~~~~

In **Read-Through** caching, the application interacts exclusively with the cache as its
primary data source. On a cache miss, the cache infrastructure itself synchronously fetches
the record from the database, loads it into memory, and returns it to the application.

- **Advantage:** Simplifies application logic by encapsulating loading logic within the cache provider.
- **Trade-off:** Requires a cache system that supports backing-store connectors and plugins.

.. _caching-write-policies:

Write Policies: Write-Through, Write-Back, and Write-Around
-----------------------------------------------------------

When updating persistent records, the synchronization sequence determines write latency,
consistency guarantees, and data loss risks.

.. figure:: assets/cache-write-strategies.svg
   :alt: Visual architectural comparison of Write-Through synchronous caching, Write-Back asynchronous queue flushing, and Write-Around cache-bypassing patterns with trade-offs in write latency, data consistency, and failure risks.
   :align: center
   :width: 100%
   :class: topic-infographic

   Comparison of write-through, write-back (write-behind), and write-around caching strategies.

.. _caching-write-through:

Write-Through
~~~~~~~~~~~~~

In **Write-Through** caching, data is written synchronously to both the cache and the
persistent database before the write request acknowledges success.

1. Application writes data to the cache.
2. The cache (or application) immediately writes the update to the primary database.
3. Once the database write commits, the operation returns success to the caller.

- **Pros:** Guarantees strong read consistency; newly written data is immediately warm in cache.
- **Cons:** Higher write latency due to two sequential storage writes; writes data that may
  never be read again (write amplification).

.. _caching-write-back:

Write-Back (Write-Behind)
~~~~~~~~~~~~~~~~~~~~~~~~~

In **Write-Back** caching, the application writes directly to the cache, which immediately
acknowledges success. The cache buffers mutations in memory or a dirty queue, flushing
them asynchronously to the persistent database in batches.

1. Application writes data to the cache.
2. The cache records the mutation, marks the key as dirty, and returns success immediately.
3. A background process batches and flushes dirty keys to the database periodically or
   upon reaching a size threshold.

- **Pros:** Lowest possible write latency; absorbs massive write bursts; deduplicates multiple
  writes to the same key before committing to disk.
- **Cons:** High risk of data loss if the cache node crashes before dirty entries are flushed;
  complex failure recovery and conflict reconciliation.

.. _caching-write-around:

Write-Around
~~~~~~~~~~~~

In **Write-Around** caching, write operations bypass the cache entirely and write directly
to the persistent database. The cache is updated only when a subsequent read operation
triggers a cache miss via cache-aside.

1. Application writes directly to the database.
2. The cache entry is either invalidated or left untouched.
3. Subsequent reads check the cache; on a miss, the updated value is read from the database
   and loaded into cache.

- **Pros:** Prevents cache pollution from write-heavy data that is rarely read again
  (e.g., event logs, archive dumps, billing receipts).
- **Cons:** The first read following a write always incurs a cache miss.

Comparison of Caching Policies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Caching Policy Comparison
   :header-rows: 1
   :widths: 18 28 27 27

   * - Strategy
     - Read Path
     - Write Path
     - Primary Trade-Off
   * - **Cache-Aside**
     - App checks cache; loads from DB on miss.
     - App writes to DB; invalidates cache key.
     - Flexible and resilient; initial miss latency.
   * - **Read-Through**
     - Cache library fetches from DB on miss.
     - Independent write strategy used.
     - Clean application code; requires specialized cache.
   * - **Write-Through**
     - Reads served directly from warm cache.
     - Synchronous write to cache and DB.
     - Strong data consistency; elevated write latency.
   * - **Write-Back**
     - Reads served directly from fast cache.
     - Writes to cache; async batch flush to DB.
     - Extreme write throughput; data loss risk on crash.
   * - **Write-Around**
     - Read miss populates cache.
     - Writes bypass cache directly to DB.
     - Zero cache pollution; subsequent read incurs miss.

.. _backend-ttl:

Key Lifecycles and Memory Management
------------------------------------

Because cache memory is expensive and physically bounded, storage systems require strict
policies for expiration and eviction.

Time to Live (TTL)
~~~~~~~~~~~~~~~~~~

**Time to Live (TTL)** defines the duration a cached entry remains valid before the cache
system marks it as expired.

Expiration Mechanics
^^^^^^^^^^^^^^^^^^^^

Modern caches use two complimentary mechanisms to reclaim expired memory:

1. **Passive Expiration (Lazy Expire):** When a client requests a key, the cache checks its
   stored expiration timestamp. If the TTL has passed, the cache deletes the key and returns
   a miss.
2. **Active Expiration (Background Sweep):** A periodic background task (e.g., Redis runs
   this 10 times per second) samples a random subset of keys with active TTLs, deletes expired
   keys, and repeats if the sample exceeds an expiration threshold.

Setting TTL Horizons
^^^^^^^^^^^^^^^^^^^^

- **Short TTL (Seconds to Minutes):** Dynamic, rapidly changing data where slight staleness
  is acceptable (e.g., live stock quotes, trending items, dashboard counts).
- **Long TTL (Hours to Days):** Semi-static data that changes infrequently (e.g., city lists,
  tax rates, localized translation dictionaries).
- **TTL Jitter:** When inserting many keys simultaneously, never assign identical TTLs.
  Add a randomized delta (e.g., :math:`\text{TTL} = \text{base} \pm \text{random}(1, 30)` seconds)
  to prevent synchronized mass expiration.

.. _caching-eviction-policies:

Cache Eviction Policies
~~~~~~~~~~~~~~~~~~~~~~~

When memory usage reaches the configured ceiling (such as ``maxmemory`` in Redis), the
system must evict existing keys to make room for new writes.

Standard Eviction Algorithms
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **LRU (Least Recently Used):** Discards keys that have not been read or written for
  the longest time. Standard policy for general workloads where recent access predicts
  future access.
- **LFU (Least Frequently Used):** Discards keys with the lowest access count over time.
  Protects frequently read items from being purged during a burst of one-off scans.
- **FIFO (First In, First Out):** Discards the oldest inserted keys regardless of recent
  access frequency.
- **Random Eviction:** Discards random keys uniformly. Useful when all keys have similar
  access patterns.
- **No-Eviction:** Rejects new write operations with out-of-memory errors while continuing
  to serve read requests.

Volatile vs. Allkeys Scope
^^^^^^^^^^^^^^^^^^^^^^^^^^

In systems like Redis, eviction policies specify the key selection scope:

- **``volatile-lru`` / ``volatile-lfu``:** Evicts least-recently or least-frequently used
  keys **only among keys with an explicit TTL**. Keys without TTL are preserved.
- **``allkeys-lru`` / ``allkeys-lfu``:** Evicts keys across the **entire dataset**, whether
  a TTL was set or not. Recommended for pure caching layers.

.. _backend-cache-invalidation:

Cache Invalidation and Data Consistency
---------------------------------------

Cache invalidation ensures that modifications to authoritative source data are reflected
in subsequent cache reads.

Invalidation Approaches
~~~~~~~~~~~~~~~~~~~~~~~

1. **Explicit Deletion (Purging):**
   When a service mutates a database entity, it issues an immediate ``DEL key`` to the cache.
   Subsequent reads incur a miss and reload fresh data from the database.
2. **Event-Driven Invalidation (CDC):**
   Database mutations trigger Change Data Capture (CDC) events via tools like Debezium or
   database triggers. An event consumer reads the write-ahead log (WAL) and publishes
   invalidation messages to message brokers (Kafka, RabbitMQ) to purge relevant cache keys.
3. **Key Versioning / Namespace Tagging:**
   Rather than executing expensive wild-card deletions (e.g., ``KEYS user:100:*``),
   incorporate a version token into the key format:

   .. code-block:: text

      user:100:profile:v1

   To invalidate all associated cached objects for user 100, increment the master version
   pointer ``user:100:version`` in cache. Subsequent lookups construct keys using the new
   version token, treating old cached entries as orphaned to be reclaimed by LRU eviction.

.. _caching-consistency:

The Dual-Write Problem and Cache Consistency
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When an application updates both a database and a cache, network delays and concurrent
requests can cause inconsistent state.

Write Ordering: Update DB First, Then Delete Cache
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

For Cache-Aside architectures, the established best practice is:

1. **Commit mutation to the primary database first.**
2. **Delete (invalidate) the cache key second.**

*Why not update the cache instead of deleting?*
Updating the cache creates write-order race conditions. If Request A and Request B write
concurrently, the database might commit in order (A then B), but network jitter could cause
the cache updates to arrive in reverse order (B then A), leaving the cache permanently out
of sync with the database.

*Why not delete the cache before updating the database?*
If Thread 1 deletes the cache key and is descheduled before the database write commits,
a concurrent Thread 2 reading the key will suffer a cache miss, read the **unmodified old
data** from the database, and write that stale value back into the cache, corrupting the
cache until TTL expiry.

Delayed Double Deletion
^^^^^^^^^^^^^^^^^^^^^^^

In read-heavy architectures with database read replicas, replication lag can cause a race:
a read miss on a replica loads stale data because the primary write has not yet replicated.
The **Delayed Double Deletion** pattern mitigates this:

1. Delete the cache key.
2. Update the primary database.
3. Sleep for a bounded duration exceeding replication lag (e.g., 500 ms).
4. Delete the cache key a second time to purge any stale value re-cached during the replication window.

.. _caching-failure-modes:

High-Concurrency Failure Modes and Defenses
-------------------------------------------

Under heavy traffic, caches are susceptible to specific failure patterns that can cascade
into total database collapse.

.. _caching-stampede:

Cache Stampede (Thundering Herd)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Cache Stampede** occurs when a heavily requested key expires or is evicted, causing
hundreds or thousands of concurrent requests to miss simultaneously. All concurrent worker
threads rush to query the database and recompute the value in parallel, saturating database
connections and CPU.

**Defenses:**

- **Distributed Mutex Lock / SingleFlight:** When a miss occurs, the worker acquires a
  short-lived distributed lock (e.g., Redis ``SET key_lock token NX PX 5000``). Only the lock
  holder queries the database and populates the cache; all other workers wait or poll.
- **Probabilistic Early Expiration (XFetch Algorithm):** Recompute the cached value in the
  background *before* the key actually expires, based on read frequency and computation time:

  .. math::

     \Delta t - \beta \cdot \delta \cdot \ln(\text{rand}()) > \text{TTL}

  where :math:`\delta` is computation duration, :math:`\beta > 0` is an aggressiveness factor,
  and :math:`\text{rand}()` returns a uniform random float between 0 and 1.
- **Stale-While-Revalidate:** The cache returns a slightly outdated value immediately while
  triggering an asynchronous background worker to fetch fresh data.

.. _caching-avalanche:

Cache Avalanche
~~~~~~~~~~~~~~~

A **Cache Avalanche** happens when a massive proportion of cached keys expire at the exact
same instant, or when the entire cache cluster crashes. The resulting tidal wave of requests
bypasses the cache and strikes the database simultaneously, triggering cascading service outages.

**Defenses:**

- **TTL Jitter:** Add a random variance (e.g., 5% to 15%) to key expiration times so
  expirations are smoothly distributed across time.
- **High-Availability Clustering:** Deploy cache infrastructure across multiple availability
  zones with automatic master-replica failover (e.g., Redis Sentinel or Redis Cluster).
- **Circuit Breakers and Rate Limiters:** Protect the database with circuit breakers
  (e.g., Resilience4j, Envoy) to drop or degrade incoming queries when database connection
  queues exceed thresholds.

.. _caching-penetration:

Cache Penetration
~~~~~~~~~~~~~~~~~

**Cache Penetration** occurs when requests query keys that do **not exist** in either the
cache or the persistent database (e.g., malicious requests for negative user IDs, random UUIDs,
or scraped URLs). Because the record does not exist, the cache never stores it, causing
every incoming request to penetrate straight through to the database.

**Defenses:**

- **Bloom Filters:** Place an in-memory Bloom filter in front of the cache. A Bloom filter
  can definitively confirm if a key *does not exist* using bit arrays and hashing. Non-existent
  requests are rejected immediately without querying cache or database.
- **Cache Null / Sentinel Objects:** On a database miss, write an empty or sentinel value
  (e.g., ``{"status": "not_found"}``) to the cache with a short TTL (e.g., 30 to 60 seconds).
  Subsequent queries hit the cached sentinel.
- **Strict Parameter Validation:** Validate request formats, ID ranges, and regex patterns
  at the API gateway before executing data lookups.

.. _caching-hot-keys:

Hot Keys
~~~~~~~~

A **Hot Key** occurs when a disproportionate percentage of total traffic targets a single
specific key (e.g., a viral social post, celebrity profile, flash-sale product). In a sharded
cache cluster, all requests for that key hit the single node holding that partition, exhausting
its network bandwidth and CPU while other nodes remain idle.

**Defenses:**

- **Two-Tier (Multi-Tier) Local Caching:** Layer a small in-process local cache (e.g.,
  Go ``sync.Map``, Python ``functools.lru_cache``) inside each application instance to absorb
  hot-key reads for 1 to 5 seconds before hitting the distributed cache.
- **Key Sharding / Salting:** Distribute the hot key across multiple cache partitions by
  appending a random suffix on writes:

  .. code-block:: text

     product:1001#1, product:1001#2, ..., product:1001#N

  Read requests randomly select a suffix between ``1`` and ``N``, balancing traffic across
  multiple cache cluster nodes.

.. _caching-warming:

Cache Warming
~~~~~~~~~~~~~

**Cache Warming** is the proactive pre-loading of critical data into the cache before
production traffic arrives. Cold starts following new service deployments, cache cluster
reboots, or marketing flash events can cause severe miss spikes.

**Techniques:**

- **Pre-Warming Scripts:** Run offline data loaders that query high-frequency entities
  from the database and populate the cache before opening ingress traffic.
- **Access Log Replays:** Replay sanitized read query traces from production logs to prime
  cache state.
- **Canary / Gradual Traffic Shift:** Route a small percentage of live traffic (e.g., 2% to 5%)
  to the newly deployed cache cluster, gradually increasing traffic as the hit ratio stabilizes.

.. _caching-distributed:

Distributed Caching and Sharding
--------------------------------

When cache data exceeds the RAM of a single physical server, caching must scale horizontally
across a distributed cluster.

.. _caching-application-cache:

Local vs. Distributed Caching
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An application cache stores values the application knows how to load or
recompute, such as a product summary, reference data, feature flags, or an
expensive report. With :ref:`caching-cache-aside`, application code owns both the
lookup key and the fallback to the source. A process-local cache avoids a
network hop. A shared cache such as Redis or Memcached lets several instances
reuse the same entry.

.. list-table:: Local vs. Distributed Caching
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Local In-Memory Cache
     - Distributed Cache (Redis/Memcached)
   * - **Latency**
     - Sub-microsecond (Direct RAM read).
     - Sub-millisecond (0.5 - 2 ms over network).
   * - **Capacity**
     - Bounded by single process / VM RAM.
     - Horizontally scalable to terabytes across nodes.
   * - **Consistency**
     - Each instance can hold a different cached version.
     - Instances can reuse one entry, which can still lag behind the source.
   * - **Node Restarts**
     - Cache is destroyed on process reboot.
     - Survives application deployments and restarts.

For example, cache a tenant's product summary as
``tenant:42:product:17:summary:v2``. Check authorization before using the
value, include any locale or other input that changes the summary in the
key, and invalidate the entry after the authoritative write commits. Measure
hit rate alongside source latency and request volume. A local miss followed
by a shared-cache hit can still avoid the database entirely.

See also :ref:`database-query-result-caching` for query-specific keys and
`Azure's cache-aside guidance <https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside>`__.

.. _caching-consistent-hashing:

Consistent Hashing
~~~~~~~~~~~~~~~~~~

In a distributed cache cluster, keys must be partitioned across nodes. Naive modulo
hashing computes the destination server using:

.. math::

   \text{server} = \text{hash}(\text{key}) \pmod N

**The Modulo Rehash Disaster:**
If the cluster has :math:`N` nodes and one node fails (or a new node is added), the modulus
changes from :math:`N` to :math:`N - 1` or :math:`N + 1`. Because the denominator changes,
virtually **100% of keys remap to different servers**, instantly invalidating the entire cache
and triggering an immediate Cache Avalanche across the database.

The Consistent Hashing Solution
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Consistent hashing maps both cache nodes and data keys to positions on a 360-degree
continuum circle (hash ring) spanning values from :math:`0` to :math:`2^{32} - 1`.

.. figure:: assets/consistent-hashing-ring.svg
   :alt: Visual representation of a consistent hashing ring mapping keys clockwise to virtual cache nodes across a 360-degree hash space, preventing cluster-wide key remapping and cache avalanches when nodes scale.
   :align: center
   :width: 100%
   :class: topic-infographic

   Consistent hashing ring and virtual nodes: Rebalancing shifts only adjacent key ranges without cluster-wide cache invalidation.

**Operation:**

1. Hash the identifiers (IP addresses or names) of each cache node to points on the ring.
2. Hash incoming keys to points on the same ring.
3. To locate the server for key :math:`K`, move **clockwise** along the ring from :math:`\text{hash}(K)`
   until reaching the first server node.
4. When a node is added or removed, **only the keys located between that node and its predecessor
   are reassigned** (:math:`\approx K / N` keys). The remaining :math:`(N - 1) / N` fraction of
   keys remain on their original nodes.

Virtual Nodes (Vnodes)
^^^^^^^^^^^^^^^^^^^^^^

With small numbers of physical servers, nodes may hash unevenly on the ring, resulting in
skewed key distribution. To solve this, each physical server is assigned multiple **Virtual Nodes**
(e.g., 100 to 256 virtual tokens per physical node: :math:`A_1, A_2, \dots, A_v`):

- **Even Distribution:** Interleaving virtual nodes across the ring ensures uniform key dispersion.
- **Heterogeneous Hardware:** Powerful servers with double the memory can be assigned double
  the virtual nodes, absorbing twice the load.
- **Graceful Failover:** When a physical node crashes, its virtual tokens are dispersed across
  the ring, distributing the orphaned keys evenly among all surviving nodes rather than
  overwhelming a single neighbor.

.. _backend-redis:

In-Memory Technologies: Redis and Memcached
-------------------------------------------

Redis and Memcached are the industry standards for distributed in-memory caching.

Redis
~~~~~

Redis is an open-source, in-memory data store supporting rich data structures, persistence,
and clustering. For an in-depth guide to Redis data structures, caching, key expiry, messaging,
persistence, and operations, see :doc:`Redis Architecture and Data Structures <redis>`.

**Core Capabilities:**

- **Rich Data Types:** Strings, hashes, lists, sets, sorted sets (leaderboards), bitmaps,
  hyperloglogs, and geospatial indexes.
- **Persistence:** Optional disk persistence via RDB (point-in-time snapshots) and AOF
  (append-only file log).
- **High Availability:** Redis Sentinel provides master monitoring and automatic failover;
  Redis Cluster provides automatic sharding across 16,384 hash slots.
- **Atomic Operations:** Individual commands such as ``INCR`` execute without another command
  interleaving on the same server. Use transactions or scripts when several operations must be
  isolated together.

Use the canonical Redis guide for the :ref:`data structure decision matrix <redis-cheat-sheet>`
and Redis-specific command examples.

**Common Redis Commands and Use Cases:**

.. list-table::
   :header-rows: 1
   :widths: 28 18 54

   * - Command
     - Structure
     - Purpose & Example Usage
   * - ``SET key val EX sec`` / ``GET key``
     - String
     - Cache HTML/JSON payloads or tokens with automatic expiration (``SET rate:u1 "42" EX 60``)
   * - ``INCR key``
     - String counter
     - Atomically increment API request counters for rate limiters without race conditions
   * - ``EXPIRE key sec`` / ``TTL key`` / ``DEL key``
     - Any key
     - Attach a time-to-live, inspect remaining seconds, or invalidate stale entries immediately
   * - ``HSET`` / ``HGET`` / ``HGETALL``
     - Hash
     - Read or update individual fields in structured objects like session profiles (``HSET user:1 role "admin"``)
   * - ``LPUSH`` / ``RPOP`` / ``LRANGE``
     - List
     - Append background jobs or recent activity items and consume them in order
   * - ``SADD`` / ``SMEMBERS`` / ``SINTER``
     - Set
     - Deduplicate tags, unique daily visitors, or compute set intersections
   * - ``ZADD`` / ``ZREVRANGE``
     - Sorted Set
     - Maintain real-time leaderboards or sliding-window rate-limit timestamps ranked by numeric score

Memcached
~~~~~~~~~

Memcached is a high-performance, multithreaded key-value storage system designed for simplicity.

**Core Capabilities:**

- **Multithreaded Architecture:** Utilizes multiple CPU cores efficiently to handle massive
  read/write throughput on large multi-core servers.
- **Slab Allocation:** Mitigates memory fragmentation by pre-allocating memory chunks of fixed sizes.
- **Simplicity:** Pure key-value model; keys and values are treated as opaque binary strings.

Technology Decision Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Redis vs. Memcached Decision Matrix
   :header-rows: 1
   :widths: 30 35 35

   * - Requirement
     - Redis
     - Memcached
   * - **Data Structures**
     - Native hashes, lists, sets, sorted sets.
     - String key / byte blob values only.
   * - **Multithreading**
     - Serialized command execution with threaded I/O.
     - Full multi-threaded concurrency.
   * - **Persistence**
     - Configurable RDB snapshots and AOF logs.
     - Pure in-memory (data lost on reboot).
   * - **Pub/Sub & Streaming**
     - Built-in pub/sub and Redis Streams.
     - Not supported.
   * - **Clustering**
     - Native Redis Cluster (16,384 hash slots).
     - Client-side consistent hashing.

Implementation Checklist
------------------------

Before deploying caching to production, verify each configuration requirement:

- [ ] **Freshness SLA:** Define maximum acceptable data staleness for each cached resource.
- [ ] **TTL & Jitter:** Assign finite TTLs to all keys; apply randomized jitter to prevent avalanches.
- [ ] **Eviction Policy:** Configure ``maxmemory`` and select appropriate eviction (e.g., ``allkeys-lru``).
- [ ] **Mutation Flow:** Implement "Update Database First, Delete Cache Second" for cache-aside mutations.
- [ ] **Stampede Protection:** Guard expensive recomputations with distributed locks or probabilistic early expiry.
- [ ] **Penetration Defense:** Block non-existent key scans with Bloom filters or cached sentinel null objects.
- [ ] **Hot Key Offloading:** Offload hot keys via short-lived local in-process memory caches.
- [ ] **Observability:** Monitor cache hit ratio, eviction counts, memory fragmentation, and database miss latency.

Related Topics
--------------

- :doc:`redis` covers the seven core in-memory data structures, streams, and geospatial indexes.
- :doc:`system_design` covers high-throughput data boundaries and scaling.
- :doc:`database` covers primary storage engines, replication, and indexing.
- :ref:`architecture-resilience-patterns` covers circuit breakers, retries, and fallbacks.
- :doc:`../networking/load_balancing` covers traffic routing, hashing, and proxy caching.
- :doc:`../backend/rest_api_design_patterns` covers HTTP caching headers and API contracts.
