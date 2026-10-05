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

.. _backend-cache-miss:

Cache Miss
----------

A cache miss happens when requested data is not found in the cache.

See the cache-aside flow above for miss handling. The matching successful case
is a cache hit, where cached data can satisfy the request.
