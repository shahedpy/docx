Caching
=======

Caching stores data that is expensive or slow to compute so future requests can
return faster.

.. _backend-cache:

Cache
-----

A cache is a fast storage layer for frequently accessed data. It may live in a
browser, CDN edge node, application memory, Redis, or another dedicated cache
system.

Good cache candidates include:

- Public assets such as images, CSS, and JavaScript.
- Expensive database query results.
- Computed dashboards and reports.
- Session or rate limit metadata.

Cache entries are usually disposable copies, not the source of truth. Decide
what happens on a cache miss or outage, and avoid caching data whose privacy,
freshness, or consistency requirements cannot be met by the chosen key and
expiration policy.

.. _backend-cache-invalidation:

Cache Invalidation
------------------

Cache invalidation removes or refreshes cached data when the source data
changes.

Common approaches:

- **TTL-based expiration** lets data expire automatically after a set time.
- **Write-through caching** updates the cache as part of a write;
  **write invalidation** instead deletes affected entries so reads reload them.
- **Event-based invalidation** clears cache entries after a domain event.
- **Versioned keys** create new keys when the data shape or source version
  changes.

Cache population and write policies
------------------------------------

Choose how reads and writes interact with the cache and source of truth:

.. list-table:: Common cache policies
   :header-rows: 1
   :widths: 23 39 38

   * - Policy
     - Behavior
     - Trade-off
   * - Cache-aside
     - The application checks the cache, reads the source on a miss, and
       populates the cache.
     - Flexible and common, but concurrent misses can repeat expensive work.
   * - Read-through
     - The cache loads a missing value from the source on the application's
       behalf.
     - Centralizes load behavior, but depends on cache support and may hide
       source access from application code.
   * - Write-through
     - The write path updates the source and cache before responding, using a
       defined order.
     - Can keep values current for reads, but adds write latency and needs
       failure handling if only one store is updated.
   * - Write invalidation
     - A successful source write removes the affected cache entry; a later
       read reloads it.
     - Avoids writing a possibly stale value into cache, but the next read
       incurs a miss.

Avoid treating cache and database writes as an atomic transaction unless the
chosen technology explicitly provides that guarantee. If an update succeeds
in one store and fails in the other, define whether to retry, invalidate, or
rebuild the cache entry.

Cache-Aside Flow
----------------

.. figure:: assets/caching-topic-map.svg
   :alt: An application first looks up a key in cache. A hit returns the value. A miss causes the
         application to query the source database, store the result in cache with a TTL, and return
         it. The cache does not directly query the database.
   :align: center
   :width: 100%
   :class: topic-infographic

   The application checks the cache and reloads missing values from the source.

The cache-aside pattern is a common way to read data:

1. The application checks the cache.
2. On a cache hit, it returns the cached value.
3. On a cache miss, it reads from the database or another source of truth.
4. It stores the result in the cache and returns it to the caller.

Caching reduces latency and database load, but cached data can become stale.
Choose an expiration and invalidation strategy that matches the freshness
requirements of the feature. Protect against stampedes when many requests can
miss the same key at once.

Cache stampedes and hot keys
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **cache stampede** happens when many requests miss or expire the same key
and all perform the expensive source lookup together. Reduce the risk by
adding randomized expiration, coalescing concurrent loads for a key, refreshing
popular entries before expiry, or serving a bounded stale value while one
request refreshes it. These techniques change freshness or implementation
complexity, so use them where a hot entry or expensive miss is measured.

A **hot key** receives much more traffic than other keys and can overload a
single cache node or backend partition. Measure request distribution, use
appropriate sharding or replicas where supported, and avoid concentrating a
large tenant or global counter on one key when the data model allows a safe
alternative.

.. _backend-redis:

Redis
-----

Redis is an in-memory data store often used for caching, queues, session data,
leaderboards, counters, and distributed locks.

Redis is popular because reads and writes are fast, data structures are useful,
and expiration can be built into each key.

.. _backend-ttl:

TTL
---

TTL means time to live. It controls how long cached data stays valid before it
expires.

Short TTLs reduce stale data but increase recomputation. Long TTLs reduce load
but can serve outdated data for longer.

Memory is finite, so caches evict entries when they reach a configured limit.
Policies such as least-recently-used or least-frequently-used favor different
access patterns; no eviction policy can compensate for caching data that is
larger or less reusable than the available memory. Monitor hit ratio,
evictions, memory pressure, source load, and stale-data symptoms together.

.. _backend-cache-miss:

Cache Miss
----------

A cache miss happens when requested data is not found in the cache.

See the cache-aside flow above for miss handling. The matching successful case
is a cache hit, where cached data can satisfy the request.
