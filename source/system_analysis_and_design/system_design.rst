System Design
=============

Design systems around traffic, data, component boundaries, and failure.
Use these guides to compare trade-offs and explain how a system behaves as it
grows.

Start with :doc:`system analysis <system_analysis>`
and :doc:`modeling <modeling>` to define the
problem and boundaries. Then follow the :doc:`backend application path
<../backend/index>` and learn :doc:`SQL <../sql/index>`,
:doc:`networking <../networking/index>`, and basic :doc:`operations
<../devops/index>`. These guides use those concepts to reason about scale and
failure.

.. _foundations-and-architecture:

.. _what-is-system-design:

System Design Scope
-------------------

System design is the process of deciding how an application is split into
components, how those components communicate, and how the system behaves as
usage and failure conditions change. It is broader than writing individual
features: it considers scalability, reliability, performance, maintainability,
and the operational cost of running the system.

Client–Server Model
-------------------

Most web applications use a client–server model:

1. A client, such as a browser or mobile application, sends a request.
2. The request travels across the network to a server.
3. The server validates and processes the request, possibly using a cache,
   database, or another service.
4. The server returns a response to the client.

Keeping this boundary clear lets clients focus on presentation and interaction
while servers own business rules, data access, and shared resources. A reverse
proxy or load balancer may sit between the client and the application servers.

Core Design Goals
-----------------

Useful system designs balance several goals:

- **Scalability** — handle more users or work by adding resources.
- **Reliability** — continue working correctly when components fail.
- **Performance** — respond within an acceptable latency budget.
- **Maintainability** — remain understandable and changeable as the system
  grows.
- **Efficiency** — use compute, storage, network, and operational resources
  responsibly.

Requirements and Capacity Estimates
-----------------------------------

Before selecting infrastructure, record the main operations, data ownership,
expected traffic, latency target, availability target, retention, and recovery
needs. Separate hard requirements from estimates that need measurement.

For a planning example, 1 million requests per day average about 11.6 requests
per second. A measured peak can be much higher; record an explicit peak factor
instead of provisioning only for the average. Estimate storage from records
per day × average record size × retention, then account for indexes, replicas,
backups, and headroom. These calculations guide load tests, not guaranteed
server capacity.

Define a latency budget across the network, proxy, application, and data calls.
Track percentiles such as p95 and p99 rather than relying only on the mean.
State whether the target covers successful requests, all requests, or a specific
operation.

.. _system-design-horizontal-scaling:

Horizontal Scaling
------------------

.. figure:: assets/system-design-concepts-topic-map.svg
   :alt: Four concrete system sketches compare a larger machine for vertical scaling, parallel
         instances behind a load balancer for horizontal scaling, copies of the same data for
         replication, and disjoint key ranges for sharding. These are alternatives or complementary
         techniques, not successive layers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compute scaling, replication, and partitioning solve different problems.

Horizontal scaling adds more servers or instances to handle increased traffic.
Instead of making one machine larger, the system spreads work across many
machines.

Horizontal scaling works best when services are stateless or when shared state
is stored outside the application process.

.. _system-design-vertical-scaling:

Vertical Scaling
----------------

Vertical scaling increases the resources of a single server, such as CPU, RAM,
disk speed, or network capacity.

Vertical scaling is simple to start with, but every machine has a practical
limit. It can also create a larger single point of failure.

.. _system-design-replication:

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

.. _system-design-sharding:

Sharding
--------

Sharding splits a database or dataset across multiple machines. Each shard owns
part of the data.

Common shard keys include tenant ID, user ID, region, or another field that
spreads data evenly.

Good sharding requires avoiding hot shards, planning cross-shard queries, and
knowing how data will be rebalanced later.

.. _system-design-rate-limiting:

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

Consistency and Failure Boundaries
-----------------------------------

Choose consistency per operation. A stale product description may be acceptable;
an inventory reservation needs protection against concurrent overselling.
Document the source of truth, transaction boundary, replica lag tolerance, and
what happens when a dependency is unavailable.

- Set timeouts within the caller's overall deadline.
- Retry only retryable failures, with a bounded budget, backoff, and jitter.
- Make repeated writes safe through idempotency or database constraints.
- Bound queues and concurrent work so overload does not consume every resource.
- Define degraded behavior and test restore or failover procedures.

Use :doc:`architecture_patterns` for circuit breakers and idempotency,
:doc:`database` for database trade-offs, :doc:`event_driven_systems` for delivery
semantics, and :doc:`../backend/shipping_checklist` for release and operational
checks.

.. _asynchronous-processing:

Architecture and distributed behavior
-------------------------------------

.. toctree::
   :maxdepth: 1

   architecture_patterns
   event_driven_systems

Data and performance
--------------------

.. toctree::
   :maxdepth: 1

   database
   caching

Interfaces, reliability, and security
-------------------------------------

After choosing component and data boundaries, refine the
:doc:`API contract <../backend/rest_api_design_patterns>`, define
:doc:`authentication and authorization <../authentication/index>`, and use the
:doc:`shipping checklist <../backend/shipping_checklist>` to review failure
handling, security, observability, and recovery. Revisit the requirements
when a design trade-off changes a promised behavior or quality target.

.. _interview-practice:

.. _learning-and-reference:

Synthesis and practice
----------------------

.. toctree::
   :maxdepth: 1

   ../programming/engineering_concepts
   interview_questions

Related Guides
--------------

- :doc:`Load balancing and reverse proxies <../networking/load_balancing>`
- :doc:`CDNs and edge caching <../networking/cdn>`
- :doc:`API fundamentals <../backend/api>`
- :doc:`Backend Development <../backend/index>`
