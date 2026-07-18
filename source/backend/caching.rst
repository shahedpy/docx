Caching
=======

Caching stores data that is expensive or slow to compute so future requests can
return faster.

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

Cache Invalidation
------------------

Cache invalidation removes or refreshes cached data when the source data
changes.

Common approaches:

- **TTL-based expiration** lets data expire automatically after a set time.
- **Write-through invalidation** updates or deletes cache entries during writes.
- **Event-based invalidation** clears cache entries after a domain event.
- **Versioned keys** create new keys when the data shape or source version
  changes.

Redis
-----

Redis is an in-memory data store often used for caching, queues, session data,
leaderboards, counters, and distributed locks.

Redis is popular because reads and writes are fast, data structures are useful,
and expiration can be built into each key.

TTL
---

TTL means time to live. It controls how long cached data stays valid before it
expires.

Short TTLs reduce stale data but increase recomputation. Long TTLs reduce load
but can serve outdated data for longer.

Cache Miss
----------

A cache miss happens when requested data is not found in the cache.

Typical flow:

1. Application checks the cache.
2. Cache miss occurs.
3. Application loads data from the source of truth.
4. Application stores the result in cache.
5. Response is returned to the caller.

The matching successful case is a cache hit, where the cache has the data and
the source of truth does not need to be queried.
