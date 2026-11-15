.. _redis-architecture-and-data-structures:

Redis Architecture and Data Structures
======================================

.. figure:: assets/redis-architecture-and-data-structures-topic-map.svg
   :alt: Architectural overview illustrating Redis as a multi-model in-memory data platform connecting Strings, Hashes, Lists, Sets, Sorted Sets, Streams, and Geospatial indexes to real-world backend workloads.
   :align: center
   :width: 100%
   :class: topic-infographic

   Redis in-memory architecture and core data structures mapped to backend workloads.

Overview
--------

**Redis** (*Remote Dictionary Server*) is an open-source, in-memory data structure store
used as a distributed cache, primary database, message broker, and streaming engine.
While developers frequently treat Redis solely as an ephemeral key-value cache, **Redis is
more than just a cache**.

Choosing the right native data structure fundamentally changes how you design backend
systems:

- Eliminates object serialization and deserialization penalties.
- Replaces expensive database row locks with single-threaded atomic operations.
- Delivers predictable sub-millisecond read and write latency at scale.
- Simplifies backend code by offloading queues, deduplication, rankings, and geofencing directly to memory.

.. _redis-core-architecture:

Core Architectural Foundations
------------------------------

Before examining individual data structures, understand the four engineering pillars
that power Redis performance:

1. **In-Memory Storage with Asynchronous Disk Persistence:**
   All data resides in physical RAM, delivering sub-millisecond response times. Optional
   persistence is achieved via **RDB** (compact point-in-time snapshots) and **AOF**
   (Append-Only File logging every write command with configurable ``fsync`` policies).
2. **Single-Threaded Event Loop (I/O Multiplexing):**
   Redis executes client commands on a single thread using an event loop backed by non-blocking
   I/O multiplexers (such as ``epoll`` on Linux or ``kqueue`` on macOS/BSD). Because commands
   execute sequentially on one thread, operations like ``INCR``, ``LPUSH``, and Lua scripts
   are **strictly atomic** without thread locking overhead or race conditions.
3. **Internal Encodings (Memory Optimization):**
   Redis transparently selects optimal low-level C data structures based on element count
   and payload size. Small collections use contiguous memory arrays (like ``listpack``
   and ``intset``) that maximize CPU L1/L2 cache locality and reduce memory pointers,
   automatically upgrading to hash tables or skip lists as collections grow.
4. **High Availability and Horizontal Partitioning:**
   **Redis Sentinel** provides automated master-replica monitoring, health checks, and
   failover. **Redis Cluster** provides horizontal scalability by sharding keys across
   16,384 hash slots using CRC16 hashing.

---

.. _redis-strings:

1. Strings: Key-Value Caching and Atomic Operations
---------------------------------------------------

The **String** is the fundamental Redis data type. A Redis string stores a binary-safe
sequence of bytes associated with a key, supporting text, serialized JSON, raw binary blobs,
or integer and floating-point counters up to 512 MB.

Internally, strings are implemented using **SDS** (*Simple Dynamic String*), which stores
the string length explicitly. This enables :math:`O(1)` length lookups and prevents buffer
overflow vulnerabilities common in standard C strings.

.. figure:: assets/redis-strings-caching-and-counters.svg
   :alt: Illustrates the simplest Redis structure showing scalar key-value storage with TTL expiration for API responses and single-threaded atomic counter increments without concurrency races.
   :align: center
   :width: 100%
   :class: topic-infographic

   Strings in action: Cache-aside with automatic TTL expiration and atomic counter increments.

.. legacy-anchor:: when-to-use-strings

String Use Cases
~~~~~~~~~~~~~~~~~

- **Cache API Responses:** Store rendered HTML, JSON API responses, or static payloads with an explicit expiration (TTL).
- **Session Tokens:** Store authentication tokens, refresh token metadata, and user session IDs with automated time-based reclamation.
- **Atomic Counters & Metrics:** Track real-time page views, API rate-limiting quotas, and distributed counters without database row contention.
- **Distributed Locks:** Acquire temporary mutual-exclusion locks using ``SET key token NX PX milliseconds``.

Redis in Action: Strings
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # Cache an API response with a 300-second (5-minute) TTL
   SET product:42 "In Stock" EX 300
   GET product:42

   # Inspect remaining time-to-live
   TTL product:42

   # Atomic rate-limiting counter (increments in O(1) without race hazards)
   INCR api:rate:user_42
   EXPIRE api:rate:user_42 60

   # Atomic batch operations across multiple keys (single network roundtrip)
   MSET config:theme "dark" config:currency "USD"
   MGET config:theme config:currency

**Complexity:** :math:`O(1)` for ``GET``, ``SET``, ``INCR``, and ``DEL``; :math:`O(N)` for ``MGET``/``MSET`` where :math:`N` is the number of keys.

---

.. _redis-hashes:

2. Hashes: Structured Object State Under a Single Key
-----------------------------------------------------

A **Hash** stores an unordered collection of field-value pairs under a single Redis key.
It represents flat records and objects identically to a dictionary, map, or database row.

Small hashes are encoded using a compact memory-contiguous structure (**listpack** in Redis 7+,
or **ziplist** in earlier versions). When the number of fields exceeds ``hash-max-listpack-entries``
(default: 128) or any value exceeds ``hash-max-listpack-value`` (default: 64 bytes), Redis
transparently converts the hash into an :math:`O(1)` hash table.

.. figure:: assets/redis-hashes-object-fields.svg
   :alt: Comparison between storing serialized JSON strings versus native Redis Hashes, highlighting field-level atomic mutations, memory savings, and zero deserialization penalties.
   :align: center
   :width: 100%
   :class: topic-infographic

   Hashes vs. serialized strings: In-place field updates prevent read-modify-write race hazards.

.. legacy-anchor:: when-to-use-hashes

Hash Use Cases
~~~~~~~~~~~~~~~~

- **User Profiles & Account Records:** Store user attributes (name, email, role, preferences) where individual attributes change independently.
- **E-Commerce Shopping Carts:** Store product IDs as fields and cart quantities as values, updating counts with ``HINCRBY``.
- **Avoiding Serialization Latency:** Instead of deserializing a 2 KB JSON payload to mutate one boolean flag, mutate only that specific field in-place.

Anti-Pattern: Serialized JSON in a String
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Storing a structured object as a serialized JSON string creates severe bottlenecks:

1. Modifying a single field requires downloading the entire string over the network.
2. The application must parse and deserialize the JSON.
3. The field is mutated in application memory.
4. The entire string is reserialized and written back with ``SET``.
5. **Race Hazard:** If two concurrent requests attempt to update different fields simultaneously, the second write silently overwrites and destroys the first update.

Hashes eliminate this problem: ``HSET user:42 city "Mumbai"`` modifies only the target field
atomically in server RAM.

Redis in Action: Hashes
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # Initialize a user profile with multiple fields
   HSET user:42 name "Asha" city "Pune" plan "Pro"

   # Retrieve a specific field
   HGET user:42 city

   # Atomically increment a numerical field
   HINCRBY user:42 login_count 1

   # Retrieve all fields and values
   HGETALL user:42

   # Delete a single field
   HDEL user:42 temp_token

**Complexity:** :math:`O(1)` for ``HGET``, ``HSET``, and ``HDEL``; :math:`O(N)` for ``HGETALL`` where :math:`N` is the number of fields.

---

.. _redis-lists:

3. Lists: Ordered Deques and FIFO Task Queues
---------------------------------------------

A **List** is an ordered sequence of string elements sorted by insertion order. Lists operate
as two-ended queues (deques), allowing elements to be pushed and popped from either the head
(left) or the tail (right) in :math:`O(1)` time.

Redis implements lists using a **quicklist**—a doubly linked list whose individual nodes are
memory-efficient ``listpack`` blocks. This design combines the fast push/pop performance of linked
lists with the compact memory layout and cache locality of arrays.

.. figure:: assets/redis-lists-fifo-queue.svg
   :alt: Illustrates ordered string sequences functioning as a FIFO job queue with LPUSH appending to the left head and BRPOP blocking-popping from the right tail.
   :align: center
   :width: 100%
   :class: topic-infographic

   FIFO queue architecture: Producers push to the left head while workers pop from the right tail.

.. legacy-anchor:: when-to-use-lists

List Use Cases
~~~~~~~~~~~~~~~

- **FIFO Work Queues:** Producers push background tasks to the left (``LPUSH``), and workers consume from the right (``BRPOP``).
- **Capped Activity Feeds:** Store the latest :math:`N` user notifications or audit events, automatically truncating older entries with ``LTRIM``.
- **Producer-Consumer Microservices:** Decouple request ingestion from asynchronous background processing without deploying heavier message brokers.

Redis in Action: Lists
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # Producer: Push tasks onto the queue (left end)
   LPUSH jobs email_101
   LPUSH jobs invoice_42

   # Worker: Non-blocking pop from the tail (right end)
   RPOP jobs

   # Worker: Blocking pop (sleeps efficiently until a job arrives; 0 means wait forever)
   BRPOP jobs 0

   # Capped List: Keep only the latest 100 activity items in constant memory
   LPUSH activity:user_42 "User logged in from 192.168.1.10"
   LTRIM activity:user_42 0 99

   # Reliable Queue Pattern: Atomically move job to a processing queue
   RPOPLPUSH jobs jobs:in_flight

**Complexity:** :math:`O(1)` for ``LPUSH``, ``RPUSH``, ``LPOP``, and ``RPOP``; :math:`O(N)` for index-based access (``LINDEX``) and range queries (``LRANGE``).

---

.. _redis-sets:

4. Sets: Guaranteed Uniqueness and Mathematical Operations
----------------------------------------------------------

A **Set** is an unordered collection of unique, non-repeating string members. Redis strictly
rejects duplicate additions. If an element already exists within the set, insertion returns ``0``
and leaves the set untouched.

Sets are internally encoded as an **intset** when all members are 64-bit signed integers and
the set contains fewer than ``set-max-intset-entries`` (default: 512). When non-integer strings
are added or size grows, Redis converts the set into a hash table where keys represent set members
and values are empty null pointers.

.. figure:: assets/redis-sets-uniqueness-and-operations.svg
   :alt: Illustrates unique unordered string storage rejecting duplicate entries and performing O(N) mathematical set operations including intersection, union, and difference.
   :align: center
   :width: 100%
   :class: topic-infographic

   Sets in action: Instant duplicate rejection and server-side set intersections (SINTER).

.. legacy-anchor:: when-to-use-sets

Set Use Cases
~~~~~~~~~~~~~~

- **Tracking Unique Identifiers:** Track unique visitors (DAU/MAU), user IDs who liked a specific post, or unique IP addresses.
- **Tagging and Categorization:** Assign multiple tags to articles, products, or catalog items.
- **Social Graph Intersections:** Find mutual followers, shared interests, or common group memberships using set algebra.

Redis in Action: Sets
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # Add members to a set (duplicates are silently discarded)
   SADD post:42:likes user7 user9 user12

   # Attempt to add user7 again (returns 0: already exists)
   SADD post:42:likes user7

   # Check membership in O(1) time
   SISMEMBER post:42:likes user7

   # Cardinality: Count total unique likes
   SCARD post:42:likes

   # Mathematical Set Operations (Executed server-side in Redis):
   # 1. Intersection: Find mutual users who liked both Post 1 and Post 2
   SINTER post:1:likes post:2:likes

   # 2. Union: Aggregate all unique users who liked either post
   SUNION post:1:likes post:2:likes

   # 3. Difference: Find users who liked Post 1 but NOT Post 2
   SDIFF post:1:likes post:2:likes

**Complexity:** :math:`O(1)` for ``SADD``, ``SREM``, ``SISMEMBER``, and ``SCARD``; :math:`O(N)` for ``SINTER``, ``SUNION``, and ``SDIFF`` where :math:`N` is the total number of elements across all compared sets.

---

.. _redis-sorted-sets:

5. Sorted Sets: Score-Ordered Rankings and Leaderboards
-------------------------------------------------------

A **Sorted Set** (commonly abbreviated as **ZSet**) is a collection of unique string members,
where each member is associated with a floating-point numeric **score**. Members remain
continuously sorted in ascending order based on their scores.

Redis implements Sorted Sets using a dual-structure architecture:

1. **Skip List (skiplist):** A probabilistic multi-level linked list that enables logarithmic
   :math:`O(\log N)` insertions, deletions, score updates, and range scans.
2. **Hash Table (dict):** Maps members to scores, enabling instantaneous :math:`O(1)` score lookups.

.. figure:: assets/redis-sorted-sets-leaderboard.svg
   :alt: Illustrates unique members associated with numeric scores, automatically sorted via skip lists and hash tables in O(log N) time for real-time leaderboards and sliding-window rate limiters.
   :align: center
   :width: 100%
   :class: topic-infographic

   Sorted Sets: Atomic score updates rebalance leaderboard ranks in O(log N) time without database queries.

.. legacy-anchor:: when-to-use-sorted-sets

Sorted Set Use Cases
~~~~~~~~~~~~~~~~~~~~~

- **Real-Time Gaming & Application Leaderboards:** Rank players, sales representatives, or content creators by dynamic point totals.
- **Sliding-Window Rate Limiters:** Store Unix millisecond timestamps as scores and unique request IDs as members, purging expired windows with ``ZREMRANGEBYSCORE``.
- **Priority Queues:** Assign priority weights as scores, allowing workers to consume the highest-priority tasks first.

Redis in Action: Sorted Sets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # Add or update members with scores: ZADD <key> <score> <member>
   ZADD leaderboard 8200 user:3
   ZADD leaderboard 7100 user:9
   ZADD leaderboard 6500 user:7

   # Update user:7 score to 9500 (automatically re-ranks member in O(log N))
   ZADD leaderboard 9500 user:7

   # Fetch Top 3 players in descending order (highest score first) with scores
   ZRANGE leaderboard 0 2 REV WITHSCORES

   # Determine user:7's 0-based rank in descending order (0 = Rank 1)
   ZREVRANK leaderboard user:7

   # Retrieve a member's current score in O(1)
   ZSCORE leaderboard user:7

Sliding-Window Rate Limiter Pattern
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To enforce a strict limit of 100 requests per 60-second sliding window without boundary-reset
spikes:

.. code-block:: text

   # 1. Add current request timestamp (in milliseconds)
   ZADD ratelimit:user_42 1738120000000 1738120000000

   # 2. Evict requests older than the 60-second window (current_time - 60,000 ms)
   ZREMRANGEBYSCORE ratelimit:user_42 0 1738119940000

   # 3. Count remaining requests in the active window
   ZCARD ratelimit:user_42

   # 4. If count <= 100, allow request; otherwise, reject with HTTP 429

**Complexity:** :math:`O(\log N)` for ``ZADD``, ``ZREM``, and ``ZSCORE``; :math:`O(\log N + M)` for range retrieval (``ZRANGE``) where :math:`M` is the number of elements returned.

---

.. _redis-streams:

6. Streams: Append-Only Event Logs and Consumer Groups
------------------------------------------------------

Introduced in Redis 5.0, **Streams** provide an append-only, chronologically ordered log
of message records. Each record consists of an auto-generated, monotonically increasing
timestamp ID (e.g., ``1738120000000-0``) and a set of key-value field pairs.

Streams are modeled after modern distributed commit logs (such as Apache Kafka), supporting
**Consumer Groups**, message distribution among cooperative workers, explicit acknowledgment
(``XACK``), and failure inspection via the **PEL** (*Pending Entries List*).

.. figure:: assets/redis-streams-consumer-groups.svg
   :alt: Illustrates persistent append-only event logs with timestamp IDs, consumer groups for message distribution across multiple workers, and acknowledgment handling via XACK.
   :align: center
   :width: 100%
   :class: topic-infographic

   Streams architecture: Multi-worker consumer groups with at-least-once delivery and XACK confirmation.

.. legacy-anchor:: when-to-use-streams

Stream Use Cases
~~~~~~~~~~~~~~~~~

- **Asynchronous Event-Driven Architectures:** Publish domain events (e.g., ``OrderCreated``, ``PaymentCaptured``) consumed by independent services.
- **Load-Balanced Worker Groups:** Distribute heavy event processing across multiple worker instances where each event is processed by exactly one worker in the group.
- **Audit Logging and Activity Tracking:** Maintain an immutable, ordered history of system operations that can be replayed from any historical offset.

Redis Streams vs. Redis Pub/Sub
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Architectural Trade-Off: Streams vs. Pub/Sub
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Redis Streams
     - Redis Pub/Sub
   * - **Data Persistence**
     - Persisted to RAM and disk (RDB/AOF); survives service reboots.
     - Ephemeral; messages are immediately destroyed after delivery.
   * - **Historical Replay**
     - Consumers can read from ID ``0`` or any past timestamp.
     - Impossible; clients miss all messages published while disconnected.
   * - **Consumer Scaling**
     - Consumer Groups divide and load-balance messages across workers.
     - Broadcast only; all connected clients receive every message.
   * - **Delivery Guarantees**
     - At-least-once delivery via Pending Entries List (PEL) and ``XACK``.
     - At-most-once delivery with zero delivery confirmation.

Redis in Action: Streams
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # 1. Producer: Append an event (* instructs Redis to auto-generate timestamp ID)
   XADD orders:events * orderId 42 customer "Ada" status "paid"

   # 2. Setup: Create a Consumer Group named 'order-workers' starting from the beginning
   XGROUP CREATE orders:events order-workers 0 MKSTREAM

   # 3. Worker A: Read new unassigned messages ('>' denotes messages never delivered to others)
   XREADGROUP GROUP order-workers worker-A COUNT 5 BLOCK 2000 STREAMS orders:events >

   # 4. Worker A: Acknowledge successful processing (removes message from PEL)
   XACK orders:events order-workers 1738120000000-0

   # 5. Recovery: Inspect unacknowledged messages after a worker crashes
   XPENDING orders:events order-workers

   # 6. Reclaim: Claim abandoned message from dead worker-A to healthy worker-B
   XCLAIM orders:events order-workers worker-B 60000 1738120000000-0

**Complexity:** :math:`O(1)` for appending events (``XADD``) and acknowledging (``XACK``); :math:`O(\log N + M)` for reading range slices (``XRANGE``).

---

.. _redis-geospatial:

7. Geospatial Indexes: Coordinates and Radius Queries
-----------------------------------------------------

Redis provides native **Geospatial Indexes** to store geographic points of interest (longitude
and latitude) and perform proximity queries.

Internally, Redis does **not** introduce a separate data type for geospatial data. Instead,
coordinates are encoded into a 52-bit integer **Geohash** using the `WGS 84` ellipsoid standard,
and stored directly as scores inside a standard **Sorted Set** (``ZSET``). Because it is backed
by a Sorted Set, all standard ZSet operations (such as ``ZREM`` and ``ZCARD``) work seamlessly
on geospatial keys.

.. figure:: assets/redis-geospatial-radius-search.svg
   :alt: Illustrates longitude and latitude coordinates encoded into 52-bit Geohash sorted sets, powering lightning-fast radius searches for nearby drivers and points of interest.
   :align: center
   :width: 100%
   :class: topic-infographic

   Geospatial radius search: Finding nearby delivery partners within a 3 km bounding horizon.

.. legacy-anchor:: when-to-use-geospatial-indexes

Geospatial Index Use Cases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Ride-Sharing & Delivery Dispatch:** Locate the nearest available delivery partners or drivers relative to a customer pickup coordinate.
- **Store & Branch Locators:** Find retail branches, ATMs, or restaurants within a 5 km radius of a mobile user.
- **Geofencing & Boundary Verification:** Check whether a delivery driver has entered a designated geofenced customer zone.

Redis in Action: Geospatial
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   # 1. Add geospatial coordinates (format: GEOADD <key> <longitude> <latitude> <member>)
   # Note: Longitude precedes latitude!
   GEOADD drivers 78.4867 17.3850 driver42
   GEOADD drivers 78.4900 17.3900 driver19
   GEOADD drivers 78.5200 17.4200 driver88

   # 2. Search for the 5 nearest drivers within a 3 km radius from customer coordinates
   GEOSEARCH drivers FROMLONLAT 78.4867 17.3850 BYRADIUS 3 km ASC COUNT 5 WITHDIST

   # 3. Calculate great-circle distance between two drivers
   GEODIST drivers driver42 driver19 km

   # 4. Retrieve stored coordinates for a specific member
   GEOPOS drivers driver42

   # 5. Remove a member when driver goes offline (standard ZREM)
   ZREM drivers driver88

**Complexity:** :math:`O(N + \log M)` where :math:`N` is the number of elements within the bounding search area and :math:`M` is the total number of members in the index.

---

.. _redis-cheat-sheet:

Architectural Cheat Sheet and Decision Matrix
---------------------------------------------

Choosing the correct structure prevents architectural antipatterns and optimizes memory.

.. figure:: assets/redis-data-structures-cheat-sheet.svg
   :alt: Comprehensive cheat sheet comparing all seven Redis data structures with primary use cases, key commands, computational time complexity, and decision heuristics.
   :align: center
   :width: 100%
   :class: topic-infographic

   Cheat sheet and selection guide: Matching application access patterns to native structures.

Comparison Table
~~~~~~~~~~~~~~~~

.. list-table:: 7 Redis Data Structures Comparison
   :header-rows: 1
   :widths: 14 30 38 18

   * - Data Structure
     - Primary Workload
     - Essential Commands
     - Time Complexity
   * - **String**
     - HTML/JSON cache, tokens, atomic counters
     - ``SET ... EX``, ``GET``, ``INCR``, ``MGET``
     - :math:`O(1)`
   * - **Hash**
     - User profiles, carts, partial object fields
     - ``HSET``, ``HGET``, ``HINCRBY``, ``HGETALL``
     - :math:`O(1)` per field
   * - **List**
     - FIFO task queues, activity feeds, timelines
     - ``LPUSH``, ``BRPOP``, ``LRANGE``, ``LTRIM``
     - :math:`O(1)` at ends
   * - **Set**
     - Deduplication, visitor DAU, social tags
     - ``SADD``, ``SISMEMBER``, ``SINTER``, ``SUNION``
     - :math:`O(1)` / :math:`O(N)`
   * - **Sorted Set**
     - Leaderboards, score rankings, rate limiters
     - ``ZADD``, ``ZRANGE ... REV``, ``ZREVRANK``
     - :math:`O(\log N)`
   * - **Stream**
     - Event pipelines, consumer groups, audit logs
     - ``XADD``, ``XREADGROUP``, ``XACK``, ``XPENDING``
     - :math:`O(1)` append
   * - **Geospatial**
     - Ride dispatch, store locators, geofences
     - ``GEOADD``, ``GEOSEARCH``, ``GEODIST``
     - :math:`O(N + \log M)`

Decision Heuristics
~~~~~~~~~~~~~~~~~~~

Use these rapid selection triggers when architecting features:

- **Need uniqueness without duplicates?** → Choose **Set** (``SADD``).
- **Need continuous ordering by numerical score or timestamp?** → Choose **Sorted Set** (``ZADD``).
- **Need a simple, ordered FIFO worker queue?** → Choose **List** (``LPUSH`` / ``BRPOP``).
- **Need partial attribute mutations on structured records?** → Choose **Hash** (``HSET``).
- **Need multi-worker event distribution with delivery acknowledgments?** → Choose **Stream** (``XADD`` / ``XREADGROUP``).
- **Need radius proximity searches on physical coordinates?** → Choose **Geospatial** (``GEOADD`` / ``GEOSEARCH``).
- **Need simple key-value lookups or atomic integer counters?** → Choose **String** (``SET ... EX`` / ``INCR``).

---

.. _redis-production-best-practices:

Production Best Practices and Anti-Patterns
-------------------------------------------

Key Naming Conventions
~~~~~~~~~~~~~~~~~~~~~~

Establish consistent, colon-delimited hierarchical key schemas across your engineering organization:

.. code-block:: text

   <namespace>:<entity_type>:<entity_id>:<attribute>

   # Examples:
   cache:product:42:details
   session:user:1098:token
   rate:ip:192.168.1.1:minute
   queue:notifications:priority

Production Anti-Patterns to Avoid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Never Run ``KEYS *`` in Production:**
   ``KEYS`` scans the entire key space synchronously, freezing the single-threaded event loop
   for seconds or minutes. Always use cursor-based non-blocking iteration with ``SCAN``,
   ``HSCAN``, ``SSCAN``, or ``ZSCAN``.
2. **Prevent Giant Keys (Unbounded Collections):**
   Avoid letting a single list, set, or hash grow beyond 10,000 elements. Very large collections
   require excessive memory re-allocations and can trigger network saturation when retrieved.
   Shard large collections across multiple keys (e.g., ``user:42:likes:2026-11``).
3. **Always Assign TTLs to Cache Keys:**
   Unbounded keys without TTLs eventually trigger out-of-memory errors or force uncontrolled
   eviction. Add randomized jitter to TTLs to prevent simultaneous mass expirations.
4. **Use Pipelining for Bulk Operations:**
   When executing hundreds of commands, wrap them in a pipeline to execute in a single network
   batch, reducing roundtrip latency from hundreds of milliseconds to under two milliseconds.

.. _redis-related-topics:

Related Topics
--------------

- :doc:`caching` covers cache-aside, write-through, stampede protection, and consistent hashing.
- :doc:`database` covers primary database engines, SQL indexing, and transaction boundaries.
- :doc:`event_driven_systems` covers messaging architectures, Kafka, RabbitMQ, and consumer groups.
- :doc:`../backend/rest_api_design_patterns` covers HTTP caching headers and API contracts.
- :doc:`../system_analysis_and_design/system_design` covers end-to-end distributed systems architecture.
