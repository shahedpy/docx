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
- Provides atomic data operations that can replace application-side read-modify-write loops.
- Can deliver very low in-memory latency when network, workload, and sizing allow.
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
2. **Serialized Command Execution:**
   Each Redis command runs without another command interleaving on the same server. This makes
   a single command such as ``INCR`` atomic relative to other clients. Redis can use threads for
   I/O and background work, so this guarantee describes command execution, not every part of the
   server or a multi-command application workflow.
3. **Internal Encodings (Memory Optimization):**
   Redis transparently selects optimal low-level C data structures based on element count
   and payload size. Small collections use contiguous memory arrays (like ``listpack``
   and ``intset``) that maximize CPU L1/L2 cache locality and reduce memory pointers,
   automatically upgrading to hash tables or skip lists as collections grow.
4. **High Availability and Horizontal Partitioning:**
   **Redis Sentinel** provides automated master-replica monitoring and failover for a
   non-clustered deployment. **Redis Cluster** partitions keys across 16,384 hash slots and can
   also promote replicas after failures. Both use asynchronous replication by default, so a
   failover can lose recent acknowledged writes.

Persistence: What Survives a Restart
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Redis keeps the active dataset in memory. Persistence settings determine which recent state can
be reconstructed after a process or host restart; they do not replace off-host backups.

.. figure:: assets/redis-persistence-options.svg
   :alt: Redis writes in-memory changes to optional RDB snapshots and AOF logs. A snapshot restores a point-in-time dataset, while an append-only log replays writes; the recovery point depends on save and fsync settings.
   :align: center
   :width: 100%
   :class: topic-infographic

   RDB snapshots and AOF logs preserve different views of Redis state for restart recovery.

- **RDB snapshots** save a compact point-in-time image. Recovery starts from the last completed
  snapshot, so writes since then may be missing after an unexpected failure.
- **AOF persistence** records write operations and replays them at startup. Its potential data
  loss depends on the configured ``appendfsync`` policy; ``everysec`` usually trades a small
  recovery window for lower write overhead than syncing every write.
- **Both enabled** provides both recovery options; Redis uses the AOF data when loading if it is
  available. Choose settings based on the data-loss window the application can tolerate.

For a backup, copy and retain recovery files outside the Redis host, and regularly test a restore.

Replication, Sentinel, and Cluster
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Replication copies a primary's write stream to one or more replicas. Replication is asynchronous
by default: the primary can acknowledge a write before replicas have applied it.

.. figure:: assets/redis-availability-and-cluster.svg
   :alt: A comparison of Redis Sentinel and Redis Cluster. Sentinel monitors one primary and its replicas and can promote a replica; Cluster distributes hash slots across primary nodes with replicas for failover.
   :align: center
   :width: 100%
   :class: topic-infographic

   Sentinel adds monitoring and failover; Cluster adds data sharding as well as replica failover.

- **Replication** provides read replicas and a copy of primary data, but replication alone does
  not automatically redirect clients after a failure.
- **Sentinel** monitors a non-clustered primary and its replicas. A quorum can authorize failover,
  promote a replica, and tell clients how to find the current primary.
- **Cluster** divides the key space into 16,384 hash slots and assigns slot ranges to primary
  nodes. Replicas can take over a primary's slots, but clients and multi-key operations must
  account for the cluster's slot routing rules.

Neither replication nor automatic failover makes Redis strongly consistent. If acknowledged
writes must never be lost, define that durability requirement separately and choose a system and
recovery design that can meet it.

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
   :alt: Illustrates Redis string storage with TTL expiration for API responses and atomic counter increments without concurrency races.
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

Redis Pub/Sub: Live Fan-Out Without Replay
------------------------------------------

Redis Pub/Sub sends a published message to clients that are subscribed to a channel at that
moment. Redis does not store the message for disconnected subscribers, and delivery is
**at-most-once**: a subscriber that is offline or cannot process a message will not receive a
retry.

.. figure:: assets/redis-pubsub-delivery-vs-streams.svg
   :alt: A Redis Pub/Sub publisher sends a live message to every connected channel subscriber, while a disconnected subscriber misses it. A Redis Stream retains entries for later reads and supports consumer-group acknowledgments.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose Pub/Sub for live broadcasts; use Streams when consumers need retained entries or acknowledgment.

.. code-block:: text

   # Subscriber connection
   SUBSCRIBE notifications

   # Publisher connection
   PUBLISH notifications "New message received"

Pub/Sub channels are independent of Redis keys and logical database numbers. Prefix channel
names with an environment or application name when isolation between deployments is needed.
Use Pub/Sub for transient signals such as live UI updates or cache invalidation hints. Use
:ref:`Redis Streams <redis-streams>` when consumers need replay, pending-entry recovery, or
consumer groups.

Transactions and Pipelining
---------------------------

Transactions and pipelines both send groups of commands, but they solve different problems.
``MULTI`` and ``EXEC`` run queued commands as one isolated sequence. A pipeline reduces network
round trips by sending multiple commands before reading their replies; it does not make them an
isolated transaction.

.. figure:: assets/redis-transactions-and-pipelining.svg
   :alt: A comparison showing MULTI and EXEC queueing commands for one isolated execution block, while a pipeline batches commands and replies to reduce network round trips without isolation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use a transaction for isolation and a pipeline for fewer request-response round trips.

.. code-block:: text

   # Queue commands; EXEC runs the sequence without another client's command in the middle
   MULTI
   SET cart:{42}:item:7 2
   HINCRBY cart:{42}:totals items 1
   EXEC

   # WATCH adds optimistic concurrency control; a changed watched key aborts EXEC
   WATCH inventory:42
   GET inventory:42
   MULTI
   DECR inventory:42
   EXEC

Redis transactions do not roll back commands that fail during execution. Validate assumptions
before queuing work, and use ``WATCH`` when the transaction must abort if a key changed since it
was read. Pipelines are useful for independent bulk operations; keep batches bounded because the
server holds queued replies until the client reads them.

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

Key Expiration and Memory Eviction
----------------------------------

Expiration and eviction both remove keys, but they have different triggers. An expiration is a
per-key deadline. Eviction is a memory-pressure policy that runs when the configured ``maxmemory``
limit is reached; it can remove a key before its TTL ends.

.. figure:: assets/redis-key-expiration-and-eviction.svg
   :alt: Two Redis key-removal paths: a key expires when its TTL deadline passes, while memory pressure at maxmemory invokes an allkeys or volatile eviction policy, or rejects data-growing writes under noeviction.
   :align: center
   :width: 100%
   :class: topic-infographic

   TTL controls a key's lifetime; maxmemory eviction responds to memory pressure.

.. code-block:: text

   # Set an expiring key and inspect its remaining lifetime
   SET otp:login:42 781204 EX 300
   TTL otp:login:42

   # Example cache policy in redis.conf
   maxmemory 256mb
   maxmemory-policy allkeys-lru

``TTL`` returns ``-2`` when a key is missing or expired and ``-1`` when it has no expiration.
``EXPIRE`` and ``PEXPIRE`` set a deadline; ``PERSIST`` removes that deadline. Redis removes
expired keys lazily when accessed and also samples keys in the background, so an expired key is
treated as absent even if physical memory reclamation has not happened yet.

Common ``maxmemory-policy`` choices include:

- **``allkeys-lru`` / ``allkeys-lfu``:** Choose candidates across the full keyspace. These fit
  cache-only datasets where any key may be recomputed.
- **``volatile-lru`` / ``volatile-lfu`` / ``volatile-ttl``:** Choose only keys that have an
  expiration set. If no keys have a TTL, these policies act like ``noeviction``.
- **``noeviction``:** Preserve existing keys and reject commands that would add data when the
  limit is reached. Applications must handle those write errors.

Pick a policy based on which keys can safely be recomputed or removed. Keep durable records out
of an evicting cache workload when possible, and monitor memory, expired-key, and eviction
counters with ``INFO``.

Redis as an Application Cache
-----------------------------

Redis provides the fast shared store; the application still owns cache population and freshness
rules. In a cache-aside read, check Redis first, load the authoritative database on a miss, then
write the value with a finite TTL. For the full pattern, invalidation trade-offs, and stampede
protection, see :ref:`Cache-Aside <caching-cache-aside>` and :doc:`Caching <caching>`.

.. code-block:: text

   GET cache:product:42
   # On a miss, the application reads product 42 from the database, then:
   SET cache:product:42 '{"id":42,"available":true}' EX 300

For updates, write the database first and delete the corresponding cache key next. A finite TTL
limits how long a missed invalidation can leave stale data. Add jitter to groups of similar TTLs
to reduce synchronized expiration spikes.

---

.. _redis-production-best-practices:

Production Best Practices and Anti-Patterns
-------------------------------------------

Security Boundaries
~~~~~~~~~~~~~~~~~~~

Redis should be reachable only by trusted application services. Bind it to a private interface,
restrict access with network rules, and do not expose the Redis port directly to the public
internet.

.. figure:: assets/redis-security-boundary.svg
   :alt: A Redis security boundary places the server on a private network reachable by trusted applications, with TLS for connections, ACL rules for users, key patterns and commands, and secrets stored outside source code.
   :align: center
   :width: 100%
   :class: topic-infographic

   Protect Redis with a private network boundary, encrypted connections, and least-privilege ACLs.

- Create named ACL users with only the commands and key patterns each service needs; avoid
  sharing an unrestricted account across applications.
- Use TLS when traffic crosses networks that are not fully trusted. Redis authentication alone
  does not encrypt credentials or data in transit.
- Keep credentials in a secret manager or protected runtime configuration, rotate them, and
  never commit them to application code or logs.
- Treat protected mode as a safety guard, not a replacement for network isolation, ACLs, or TLS.

See the :doc:`backend security guide <../backend/web_security_threats>` for broader application
security practices.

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
   ``KEYS`` scans the entire key space synchronously, blocking Redis command execution for
   seconds or minutes. Always use cursor-based iteration with ``SCAN``,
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

Official Redis Documentation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- `Redis data types <https://redis.io/docs/latest/develop/data-types/>`_
- `Pub/Sub <https://redis.io/docs/latest/develop/pubsub/>`_
- `Transactions <https://redis.io/docs/latest/develop/using-commands/transactions/>`_
- `Pipelining <https://redis.io/docs/latest/manual/pipelining/>`_
- `Key eviction <https://redis.io/docs/latest/reference/eviction/>`_
- `Persistence <https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/>`_
- `Replication <https://redis.io/docs/latest/operate/oss_and_stack/management/replication/>`_
- `Sentinel <https://redis.io/docs/latest/management/sentinel/>`_ and
  `Cluster scaling <https://redis.io/docs/latest/management/scaling/>`_
- `Security <https://redis.io/docs/latest/manual/security/>`_
