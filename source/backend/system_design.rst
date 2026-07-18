System Design Concepts
======================

System design focuses on shaping software so it can handle real traffic,
failure, growth, and operational constraints.

Horizontal Scaling
------------------

Horizontal scaling adds more servers or instances to handle increased traffic.
Instead of making one machine larger, the system spreads work across many
machines.

Horizontal scaling works best when services are stateless or when shared state
is stored outside the application process.

Vertical Scaling
----------------

Vertical scaling increases the resources of a single server, such as CPU, RAM,
disk speed, or network capacity.

Vertical scaling is simple to start with, but every machine has a practical
limit. It can also create a larger single point of failure.

Replication
-----------

Replication maintains copies of data across multiple servers.

Common goals:

- Improve read capacity.
- Increase availability.
- Support disaster recovery.
- Keep data close to users in different regions.

Replication introduces consistency tradeoffs because replicas may lag behind
the primary data source.

Sharding
--------

Sharding splits a database or dataset across multiple machines. Each shard owns
part of the data.

Common shard keys include tenant ID, user ID, region, or another field that
spreads data evenly.

Good sharding requires avoiding hot shards, planning cross-shard queries, and
knowing how data will be rebalanced later.

Rate Limiting
-------------

Rate limiting restricts how many requests a client can make within a time
window.

It protects systems from abuse, accidental overload, expensive repeated calls,
and unfair resource usage.

Common strategies:

- Fixed window counters.
- Sliding windows.
- Token buckets.
- Leaky buckets.

Return ``429 Too Many Requests`` when a caller exceeds the allowed limit.
