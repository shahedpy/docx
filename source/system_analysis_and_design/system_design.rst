System Design
=============

Design systems around traffic, data, component boundaries, and failure.
Use these guides to compare trade-offs and explain how a system behaves as it
grows.

Start with :doc:`system analysis <system_analysis>`, the :doc:`Software
Requirements Specification <software_requirements_specification>`, and
:doc:`modeling <modeling>` to define the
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

.. figure:: assets/system-request-architecture-boundaries.svg
   :alt: A client request uses DNS, HTTPS, and identity to reach an application API. The application
         accesses data and cache, dispatches asynchronous work, and interacts with external services.
         Deployment, monitoring, and recovery apply across these system boundaries.
   :align: center
   :width: 100%
   :class: topic-infographic

   A request connects protocol, application, data, and operational boundaries.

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

How Systems Grow
----------------

Systems often begin with one application deployment and one primary data
store. As use grows, a new component can address a measured limit or a
reliability requirement. The sequence below is a learning aid, not a required
architecture: teams may skip a step, use several responses together, or need
them in a different order. First check the code, queries, and capacity of the
existing service; add the smallest change that meets the requirement.

.. list-table:: Common pressures and the trade-offs of possible responses
   :header-rows: 1
   :widths: 24 43 33

   * - Pressure
     - Possible response
     - Cost to plan for

   * - Application instances reach their capacity, or one host must not be a
       single point of failure.
     - After right-sizing and profiling, run multiple stateless application
       instances behind a :doc:`load balancer <../networking/load_balancing>`.
     - Sessions and uploaded files need shared storage or deliberate routing.
       Health checks, deployment behavior, and the load balancer's own
       availability also need attention.

   * - Repeated hot reads or expensive lookups dominate database work.
     - Use a :doc:`cache <caching>` for data that can be reused within an
       acceptable freshness window.
     - Cached values can be stale. Expiration, invalidation, cache failure,
       and stampedes add behavior to operate.

   * - Read demand exceeds what the primary database can serve after query
       and index work.
     - Add :ref:`read replicas <system-design-replication>` when the workload
       is read-heavy and its freshness requirements allow replica lag.
     - Writes still go to the primary in common setups. Replication lag and
       read routing can produce stale reads.

   * - One database node no longer meets the data or throughput requirement.
     - Consider :ref:`sharding <system-design-sharding>` after measuring the
       limits of a larger node and database-native partitioning.
     - Shard-key choice affects hot spots, cross-shard queries, transactions,
       and later rebalancing.

   * - Images, videos, or other large files consume database space and
       complicate backups.
     - Store file bytes in object storage such as S3 or R2; keep application
       metadata and object references in the database. See
       :doc:`storage and recovery guidance <../devops/backup_recovery>` and
       :doc:`S3 operations <../devops/aws/s3>`.
     - Access control, lifecycle, deletion, and recovery now span the
       database and object store.

   * - Users are far from the origin, or reusable public assets make repeated
       origin trips expensive.
     - Serve cacheable content through a nearby :doc:`CDN
       <../networking/cdn>` edge.
     - Cache policy and invalidation matter. Private or personalized
       responses need controls that prevent one user's data reaching another.

   * - Slow work makes users wait for a request to finish.
     - Put suitable work on a :doc:`queue with background workers
       <event_driven_systems>` and return before that work completes.
     - Delivery can repeat and results become asynchronous. Make handlers
       retry-safe and define retries, backpressure, and failed-message
       handling.

   * - A host, zone, region, or dependency failure exceeds the acceptable
       downtime or data-loss target.
     - Design redundancy and failover around the required failure domains;
       define and test recovery objectives. See
       :doc:`backup and disaster recovery <../devops/backup_recovery>`.
     - Redundancy adds coordination and failover behavior, and a replica is
       not a substitute for a protected backup or a tested restore.

   * - Operators cannot tell whether the service is slow, failing, or losing
       work across its components.
     - Expand :doc:`observability <../devops/observability>` with correlated
       logs, metrics, and traces for the application, data stores, queues,
       and dependencies.
     - Telemetry needs useful signals, access controls, retention, and an
       alert path. Start measuring from the first deployment; do not wait
       until the architecture is distributed.

Every added component creates another failure mode and operating cost. A
queue may deliver a task twice, a cache may serve old data, a replica may lag,
and a shard may make a query harder. Tools such as Kafka, Kubernetes,
microservices, or several database technologies are useful when a concrete
requirement justifies those costs; they are not a checklist for making an
application production-ready. See :doc:`architecture patterns
<architecture_patterns>` and :doc:`Kubernetes <../devops/kubernetes/index>`
for their respective trade-offs.

.. _system-design-scaling-strategies:

Compute Scaling Strategies
--------------------------

.. figure:: assets/vertical-vs-horizontal-scaling.svg
   :alt: Animated 3-step comparison of system scaling strategies: Step 1 shows single-server saturation when surge traffic exhausts CPU and memory. Step 2 illustrates vertical scaling (scale-up) where hardware is upgraded to a larger machine, facing physical hardware ceilings and single points of failure. Step 3 demonstrates horizontal scaling (scale-out) where an elastic pool of instances automatically adds capacity when busy and deprovisions machines when quiet.
   :align: center
   :width: 100%
   :class: topic-infographic

   Single-server saturation, vertical scale-up limits, and horizontal auto-scaling elasticity.

When application traffic grows beyond the capacity of a single server, teams face
two primary compute scaling paths: upgrading the existing host (vertical scaling)
or distributing traffic across a pool of hosts (horizontal scaling).

.. _system-design-vertical-scaling:

Vertical Scaling (Scale-Up)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Vertical scaling increases the resources of a single server, such as CPU cores,
RAM, disk speed, or network bandwidth:

- **Advantages**: Simple to implement immediately; requires zero changes to
  application code, database queries, or session management.
- **Hardware ceiling**: Every machine has a physical limit (sockets, memory bus,
  hypervisor boundaries). Beyond a certain threshold, larger machines become
  prohibitively expensive or physically impossible to purchase.
- **Single point of failure**: The entire system remains on one physical or
  virtual host. Routine maintenance, OS kernel upgrades, or a hardware failure
  causes complete application downtime.

.. _system-design-horizontal-scaling:

Horizontal Scaling (Scale-Out)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Horizontal scaling adds more servers or compute instances behind a :doc:`load
balancer <../networking/load_balancing>` to distribute traffic:

- **Elastic auto-scaling**: Cloud infrastructure can automatically add instances
  when traffic spikes (scale-out) and terminate idle instances when quiet
  (scale-in) to optimize operating costs.
- **High availability**: The failure of an individual node does not bring down
  the service; the load balancer routes requests to surviving healthy nodes.
- **Stateless design requirement**: Horizontal scaling requires application
  instances to be stateless. Session state, temporary uploads, and background
  jobs must be stored externally in shared caches, object stores, or databases.

.. _system-design-data-scaling-and-partitioning:

Data Scaling and Partitioning
-----------------------------

.. figure:: assets/system-design-concepts-topic-map.svg
   :alt: Four concrete system sketches compare a larger machine for vertical scaling, parallel
         instances behind a load balancer for horizontal scaling, copies of the same data for
         replication, and disjoint key ranges for sharding. These are alternatives or complementary
         techniques, not successive layers.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compute scaling, replication, and partitioning solve different problems.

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

These algorithms make different choices about bursts and boundary behavior:

.. list-table:: Common rate-limiting algorithms
   :header-rows: 1

   * - Algorithm
     - Behavior
     - Trade-off
   * - Fixed window
     - Counts requests in fixed intervals, such as each minute.
     - Simple and inexpensive, but a client can send a burst on both sides of
       a window boundary.
   * - Sliding log or exact window
     - Counts requests over the preceding rolling interval.
     - Precise boundary behavior, with more state or computation per client.
   * - Sliding-window counter
     - Estimates a rolling count from the current and previous fixed windows.
     - Uses less state than an exact log, with an approximate count.
   * - Token bucket
     - Tokens refill at a configured rate; each request consumes a token.
     - Allows a bounded burst while limiting the long-term average rate.
   * - Leaky bucket
     - Processes requests at a steady configured rate or queues them up to a
       bound.
     - Smooths bursts; queued work adds latency and must have a capacity limit.

For example, a bucket with a capacity of 20 tokens and a refill rate of 2
tokens per second can admit a burst of up to 20 requests when full, while
limiting its sustained average to about 120 requests per minute. A request
that arrives with no token is rejected or delayed, depending on the service's
policy.

Choose the key and scope deliberately. A limit may apply per account, API key,
IP address, endpoint, or organization. IP-based limits can group many users
behind NAT or be evaded by distributed clients. If an application uses the
client address from a forwarded header, accept that header only from a
configured trusted proxy; otherwise a caller may spoof it.

When a caller exceeds the limit, return ``429 Too Many Requests``. A
``Retry-After`` response header can tell the client when to retry, as a delay
in seconds or an HTTP date. In a multi-instance deployment, the counter or
token state must be coordinated or partitioned consistently; independent
in-memory counters on each instance multiply the effective allowance. Updates
to shared counters need an atomic operation to avoid concurrent requests
over-counting or receiving extra capacity. See :doc:`../backend/api` for API
rate-limit design context and `RFC 9110
<https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after>`__ for the
``Retry-After`` semantics.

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

Review foundational architectural patterns in
:doc:`Architecture Patterns <architecture_patterns>`
and practice system design trade-offs:

.. toctree::
   :maxdepth: 1

   interview_questions

Related Guides
--------------

- :doc:`Architecture Patterns <architecture_patterns>`
- :doc:`Load balancing and reverse proxies <../networking/load_balancing>`
- :doc:`CDNs and edge caching <../networking/cdn>`
- :doc:`API fundamentals <../backend/api>`
- :doc:`Backend Development <../backend/index>`
