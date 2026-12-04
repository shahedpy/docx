System Design
=============

Design systems around traffic, data, component boundaries, and failure.
Use these guides to compare trade-offs and explain how a system behaves as it
grows.

Start with :doc:`system analysis <system_analysis>`, the :doc:`Software
Requirements Specification <software_requirements_specification>`, and
:doc:`modeling <modeling>` to define the
problem and boundaries. Follow the step-by-step :doc:`System Design Roadmap <roadmap>`
for the complete 4-phase, 20-milestone engineering curriculum progressing from
computer and networking fundamentals to distributed consensus, microservices, and
progressively more complex practice designs. Then follow the :doc:`backend application path
<../backend/index>` and learn :doc:`SQL <../sql/index>`,
:doc:`networking <../networking/index>`, and basic :doc:`operations
<../devops/index>`. These guides use those concepts to reason about scale and
failure.

Four Views of a Growing System
------------------------------

Use these views to connect the main architecture decisions. Each guide below
includes focused diagrams alongside the detailed trade-offs and operating
considerations.

.. list-table:: System design topics and their canonical guides
   :header-rows: 1
   :widths: 20 43 37

   * - View
     - Follow the path
     - Start with
   * - **Request path**
     - Client and DNS, then edge delivery, load balancing, application
       instances, data stores, and deferred work.
     - :ref:`Client–Server Model <client-server-model>`,
       :doc:`CDNs <../networking/cdn>`,
       :doc:`load balancing <../networking/load_balancing>`, and
       :doc:`event-driven systems <event_driven_systems>`.
   * - **Traffic scaling**
     - Estimate average and peak demand; address the measured bottleneck with
       compute scaling, caching, or edge delivery.
     - :ref:`Capacity Planning and Performance Optimization
       <system-design-capacity-planning>`,
       :ref:`Compute Scaling Strategies <system-design-scaling-strategies>`,
       and :doc:`caching <caching>`.
   * - **Data scaling**
     - Improve queries and indexes first, then consider read replicas or
       partitioning while accounting for lag and consistency.
     - :ref:`Data Scaling and Partitioning
       <system-design-data-scaling-and-partitioning>`,
       :ref:`Consistency Models and CAP <system-design-consistency-models>`,
       and :doc:`database guidance <database>`.
   * - **Async reliability**
     - Buffer work with bounded queues, control request rates, and make
       retries safe with deadlines, backoff, and idempotency.
     - :doc:`event-driven systems <event_driven_systems>`,
       :doc:`rate limiting <rate_limiting>`, and
       :ref:`Resilience Patterns <architecture-resilience-patterns>`.

.. _catalog-request-architecture:

A catalog request through common components
-------------------------------------------

A product listing connects the components above. The browser may fetch
images from a CDN while the API request goes through a gateway and load
balancer. The API can read a cached public product card or fetch it from
its database partition on a miss. A rate limiter can reject excess
requests at the API boundary. A queue can let workers refresh the search
index after product edits.

.. code-block:: text

   Browser --> CDN --> cached image or image origin

   Browser --> gateway / rate limit --> load balancer --> catalog API
                                           catalog API --> cache
                                           catalog API --> database on a miss

   Product edit --> durable change event --> queue --> search index worker

These paths fail differently. A cold cache can increase database reads, a hot
partition can slow a small part of the catalog, and a slow index worker can
leave search stale while product pages still load. Measure database time,
per-partition traffic, and queue age separately. Choose each component based
on the bottleneck or requirement it addresses.

.. _foundations-and-architecture:

.. _what-is-system-design:

System Design Scope
-------------------

System design is the process of deciding how an application is split into
components, how those components communicate, and how the system behaves as
usage and failure conditions change. It is broader than writing individual
features: it considers scalability, reliability, performance, maintainability,
and the operational cost of running the system.

High-Level Design and Low-Level Design
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

High-level design (HLD) sets the system boundary, major components, data flows,
interfaces, and deployment shape. Low-level design (LLD) refines selected
components into schemas, API details, algorithms, state transitions, and error
handling. HLD establishes the constraints that LLD must satisfy; detailed
decisions can reveal a need to revisit the higher-level design.

.. list-table:: Design Detail from HLD to LLD
   :header-rows: 1
   :widths: 22 39 39

   * - Aspect
     - High-level design
     - Low-level design
   * - Main question
     - Which components and boundaries meet the requirements?
     - How does a component implement its behavior and data rules?
   * - Typical content
     - Services, protocols, data ownership, deployment, capacity, and failure
       boundaries.
     - Classes or modules, schemas, endpoint details, algorithms, validation,
       and error handling.
   * - Useful views
     - Component or deployment diagrams and major request flows.
     - Sequence, state, class, or schema details for a specific behavior.

Use the :doc:`modeling guide <modeling>` to choose a diagram for the question
being answered. A design document may contain both levels, but should label
assumptions and decisions clearly.

.. _client-server-model:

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

Two-tier and three-tier layouts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

"Tier" describes a logical application boundary; it does not require every
tier to run on a separate physical machine.

.. list-table:: Common client, application, and data layouts
   :header-rows: 1
   :widths: 23 38 39

   * - Layout
     - Structure
     - Design trade-off
   * - Two-tier
     - A client application communicates directly with a database server.
     - Simple for a small or internal application, but client updates,
       database access control, and scaling can become difficult.
   * - Three-tier
     - A presentation client calls an application tier, which owns business
       rules and accesses the data tier.
     - Separates responsibilities and can scale tiers independently, while
       adding a network boundary and another component to operate.

For web applications, keep database credentials and business rules in the
server-side application tier. Choose boundaries based on requirements and
security rather than the tier count alone.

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

.. _video-service-design-worked-example:

From requirements to a video service design
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Suppose a small learning platform needs recorded lessons. Start with the two
core actions, upload a lesson and play it, and give each action a measurable
target. One possible playback target is a p95 time to first frame under two
seconds on a defined device and network profile. An upload can complete before
processing finishes if the author can see a processing status.

At an illustrative load of 500 concurrent viewers and an average delivered
bitrate of 3 megabits per second, the playback path needs roughly 1.5 gigabits
per second before protocol overhead. If a CDN serves 95% of media bytes from
cache, roughly 75 megabits per second must come from the origin under that
assumption. Cold starts, new releases, and traffic spread across regions can
reduce the hit rate. Measure the origin independently.

At the system level, store original video in object storage, enqueue
transcoding, and serve finished renditions through the CDN. At the component
level, define the transitions from uploaded to processing to ready or failed.
Give each transcoding job a stable identity so that retries do not publish
duplicate renditions. A small deployment can start with one worker pool and
split it when queue wait breaches the processing target.

.. _system-design-capacity-planning:

Capacity Planning and Performance Optimization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use estimates to size a representative load test, then replace assumptions with
measurements. Average request rate is a starting point, not a safe peak target:

.. code-block:: text

   average requests per second = requests per day / 86,400
   estimated peak rate = average rate × measured or assumed peak factor

For example, 100 million requests per day average about 1,157 requests per
second. A 5× peak would be about 5,800 requests per second. Measure daily,
weekly, and seasonal peaks where they apply, and state the margin used for
unexpected bursts.

.. figure:: assets/capacity-estimation-traffic-steps.svg
   :alt: Worked traffic estimate from 10 million total users to 2 million daily active users, 20 million requests per day, about 231.5 average requests per second, and an estimated peak near 1,157 requests per second at a five-times peak factor. A trace shows that peak traffic exceeds the daily average.
   :align: center
   :width: 100%
   :class: topic-infographic

   Make each traffic assumption visible, then test the estimated peak under a representative workload.

Estimate other resources from the workload:

* **Storage:** records per retention period × average stored size. Include
  indexes, metadata, replicas, backups, compression, and expected growth as
  separate assumptions; each can have a different multiplier.
* **Network bandwidth:** requests per second × average request and response
  size. Account for uploads, downloads, protocol overhead, retries, and any
  CDN or cache traffic that does not reach the application origin.
* **Memory:** measure the application working set, cache, runtime overhead,
  connection pools, and buffers at realistic concurrency. Per-instance memory
  use can grow as concurrency and queue depth increase.
* **Latency:** track a distribution such as p50, p95, and p99. Tail latency
  reveals slow requests hidden by a healthy average and helps set realistic
  objectives and deadlines.

For the mathematical foundations, interactive animations, and diagnostic
workflows connecting round-trip delay, processing rate, and link capacity, see
:doc:`Latency, Throughput, and Bandwidth <../networking/latency_throughput_bandwidth>`.

To find a bottleneck, load-test a representative mix of requests and data,
then correlate latency and errors with CPU, memory, disk I/O, network use,
database query plans, connection pools, and queue depth. Profile the slow path
and optimize the measured constraint. Re-run the same workload after each
change; adding instances will not fix a saturated database, a hot key, or an
inefficient query by itself.

.. legacy-anchor:: how-systems-grow

System Growth and Evolution
---------------------------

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

.. _system-design-auto-scaling:

Auto Scaling
~~~~~~~~~~~~

Auto scaling automatically adjusts the number of running compute instances or
containers in response to measured demand rather than relying on manual
capacity changes:

- **Metric and schedule triggers**: Scale-out and scale-in policies evaluate
  thresholds such as average CPU utilization (for example, ``CPU > 70%``),
  memory pressure, request rate per target, or worker queue depth.
- **Scale-out vs. scale-in stability**: Use warm-up periods, readiness health
  checks, and scale-in cooldown windows so transient spikes do not trigger
  rapid provisioning and termination oscillation ("flapping").
- **Common platforms**: Cloud scaling groups (**AWS Auto Scaling**) and
  container orchestrators (**Kubernetes Horizontal Pod Autoscaler**) handle
  unpredictable burst workloads such as flash sales and product launches while
  keeping idle baseline costs low. For target tracking and multi-AZ setups, see
  :doc:`../devops/aws/elastic_load_balancing_and_auto_scaling`.

.. _scale-a-viral-burst:

Scaling through a viral traffic burst
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider a recipe site that expects a link to be shared during a live event.
Most readers request the same public article, with a smaller share signing in
or posting comments. Measure each path separately so an inexpensive cache hit
does not hide a slow write.

1. Compare request rate, tail latency, error rate, and saturation against the
   normal baseline. Separate CDN hits, application work, and database work.
2. Cache public assets and eligible article responses. Keep personalized
   responses outside a shared cache unless its cache key and response policy
   cover all relevant user differences.
3. Scale application instances behind a load balancer when compute is the
   constraint. Move session state out of individual instances before relying
   on interchangeable servers. Apply a total database connection budget so
   each additional application instance does not create extra pressure at
   the database.
4. Add capacity ahead of a known event when instances take time to become
   healthy. Use a demand signal such as concurrency per instance to handle
   remaining uncertainty, then remove spare capacity after the load subsides.

Rehearse both a sudden spike and a sustained event with a representative
traffic mix. Include cold caches and a lost application instance. Verify that
healthy capacity comes online before the latency budget is exhausted, and that
the database remains within its connection and write limits. See the
`AWS Well-Architected guidance on scaling with demand
<https://docs.aws.amazon.com/wellarchitected/latest/framework/rel07.html>`__.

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

.. figure:: assets/replication-vs-sharding.svg
   :alt: Comparison of database replication, where a primary and two replicas hold the same complete rows, with sharding, where three shards own distinct user ID ranges. Replication copies data; sharding divides data ownership.
   :align: center
   :width: 100%
   :class: topic-infographic

   Replication copies data to other nodes; sharding routes disjoint keys to different owners.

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

Primary-replica replication
~~~~~~~~~~~~~~~~~~~~~~~~~~~

In a common primary-replica setup, writes go to the primary and changes are
copied to one or more replicas. Replicas can serve read traffic when the
application accepts the consistency guarantees the database provides.

Replication may be synchronous or asynchronous:

.. list-table:: Replication trade-offs
   :header-rows: 1
   :widths: 22 39 39

   * - Mode
     - Write behavior
     - Main trade-off
   * - Synchronous
     - The primary waits for the configured replica acknowledgement before
       confirming a write.
     - Adds latency and can make writes unavailable when a required replica
       cannot acknowledge. The exact acknowledgement point depends on the
       database and configuration.
   * - Asynchronous
     - The primary can confirm a write before replicas receive or apply it.
     - Reduces write latency, but replicas can serve stale data and a failover
       may lose changes that had not reached the promoted replica.

Read replicas help when measured read demand is the bottleneck. Route a read
that must observe a just-completed write to the primary or use a database
consistency feature that guarantees read-after-write behavior. Record the
acceptable replica lag and define what the application does when a replica is
too far behind.

Conflict resolution
~~~~~~~~~~~~~~~~~~~

Concurrent writes to independently writable replicas need a conflict policy.
Prefer a single writer for a record when the application requires one ordered
history. In multi-writer designs, possible approaches include:

* **Last-write-wins** selects one update using a timestamp or version rule.
  It is simple, but a concurrent update can be discarded; wall-clock timestamps
  alone are unsafe when clocks are not sufficiently synchronized.
* **Version vectors** can identify that two versions changed independently.
  They help detect concurrency but still require an application or user to
  merge the values.
* **Application merge or a CRDT** can preserve concurrent updates when the
  data type has a well-defined merge rule. CRDTs fit specific data types and
  do not automatically resolve arbitrary business conflicts.

Choose based on the data's meaning and make conflict resolution observable.

Failover
~~~~~~~~

Failover promotes a replica after the primary is considered unavailable. The
procedure must select an eligible replica, prevent the old primary from
accepting conflicting writes, update clients or routing, and rejoin or rebuild
the former primary safely. Automated promotion reduces recovery time but still
needs monitoring and a tested recovery plan. Replication is not a backup: an
accidental deletion or corrupt write can be copied to every replica. Keep
independent backups and verify restores; see :doc:`backup and disaster
recovery <../devops/backup_recovery>`.

.. _system-design-sharding:

Sharding
--------

Sharding splits a database or dataset across multiple machines. Each shard owns
part of the data.

Partitioning divides a dataset into smaller parts, often within one database
cluster. Sharding distributes those parts across separate database nodes or
clusters; products and teams may use the terms differently, so state the
actual deployment boundary.

Common sharding approaches include:

.. list-table:: Sharding approaches
   :header-rows: 1
   :widths: 19 41 40

   * - Approach
     - How data is assigned
     - Trade-off
   * - Range-based
     - A value range, such as IDs or dates, maps to a shard.
     - Supports range scans, but an active range can become a hot shard.
   * - Hash-based
     - A hash of the shard key maps a record to a shard.
     - Often spreads similar keys more evenly, but range queries may touch
       many shards and rebalancing can move data.
   * - Directory-based
     - A lookup service maps a key or tenant to a shard.
     - Allows flexible placement, but the directory becomes another stateful
       dependency to scale and recover.

Choose a shard key using the actual query and write patterns. Prefer a stable
key with enough distinct values and an even distribution; avoid low-cardinality
or monotonically increasing keys when they concentrate traffic on one shard.
Also consider whether common queries include the key. Queries that span shards
need fan-out, aggregation, or a separate read model, and moving data later
requires a planned rebalancing procedure. For a step-by-step shard-key routing
example and operational trade-offs, see :ref:`database-horizontal-sharding`.

.. _system-design-distributed-id-generation:

Distributed ID Generation
-------------------------

An identifier must remain unique across the writers and shards that create
records. Choose a generation strategy from the required ordering, collision
risk, coordination cost, storage format, and client compatibility. A
sequential identifier is not automatically required, and an ID must never be
treated as proof that a caller is authorized to access a record.

.. figure:: assets/distributed-id-generation-strategies.svg
   :alt: Qualitative map of database sequences, UUIDv4, UUIDv7, and Snowflake-style IDs by coordination needs and time sortability. Notes call out UUID collision probability, UUIDv7 clock behavior, and worker-ID and clock requirements for Snowflake-style generators.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare coordination and ordering before choosing how distributed writers create IDs.

.. list-table:: Common identifier generation strategies
   :header-rows: 1
   :widths: 22 29 49

   * - Strategy
     - Coordination and ordering
     - Design considerations
   * - Database sequence
     - A database or ticket service coordinates allocations and returns an
       ordered sequence.
     - Straightforward for one authority. A shared allocator may limit
       availability or throughput as independent writers and shards grow.
   * - UUIDv4
     - Each writer can generate a random UUID without a central allocator;
       values are not time-sortable.
     - Uniqueness is probabilistic, so retain a database uniqueness constraint
       and handle the rare conflict.
   * - UUIDv7
     - A Unix timestamp in milliseconds occupies the most significant 48 bits;
       random bits or optional counter and sub-millisecond fields fill the
       remaining space.
     - Values sort roughly by timestamp, not by causality or a strict global
       sequence. Clock behavior and implementation policy affect ordering.
   * - Snowflake-style ID
     - A writer combines time, an assigned worker identifier, and a per-time
       sequence to generate IDs locally.
     - Prevent worker-ID reuse and define how the generator handles clock
       rollback, sequence exhaustion, and worker restarts.

RFC 9562 specifies UUIDv7 and its timestamp and random or monotonicity fields.
Twitter's original Snowflake design illustrates the time, worker, and sequence
approach. Treat Snowflake-style IDs as a family of designs, not a universal bit
layout. See `RFC 9562, section 5.7 <https://www.rfc-editor.org/rfc/rfc9562.html#section-5.7>`__
and the original `Announcing Snowflake <https://blog.x.com/en/engineering/announcing-snowflake>`__.

For every strategy, enforce uniqueness at the data boundary and verify that
serialized IDs fit all client runtimes. Use object-level authorization even
when identifiers are difficult to guess.

.. _system-design-object-storage:

Object Storage
--------------

Object storage keeps each file as an object with a key and metadata inside a
bucket or container. Applications access objects through provider APIs rather
than mounting a hierarchical filesystem. A key can contain slash characters
to group names by prefix, but these prefixes do not necessarily represent real
directories.

Use object storage for uploaded media, documents, backups, logs, and other
large or immutable blobs. Keep application records, permissions, and searchable
business fields in a database; store the object key and needed metadata there
so the application can find and authorize the object.

Direct uploads and large files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For a direct upload, the application authenticates the user, checks the
requested operation, and issues a short-lived pre-signed URL scoped to one
object and method. The client uploads to object storage, avoiding the
application server as a bandwidth relay. Before treating the file as trusted
application data, verify the completed object and its expected size or
checksum. Validate the content independently of a client-supplied filename
or content type.

.. figure:: assets/object-storage-direct-upload.svg
   :alt: A client asks an application API for upload authorization and receives a short-lived URL. The API stores the object key and status in a metadata database. The client uploads file bytes directly to private object storage and reports completion so the API can verify and finalize the record.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep authorization and searchable metadata in the application while the client transfers large file bytes directly to object storage.

Multipart upload divides a large object into parts that can be transferred and
retried independently. It helps with large files and unreliable connections;
incomplete uploads need a cleanup policy because stored parts may remain until
they are explicitly aborted or expired by a provider lifecycle rule.

.. _object-storage-caching:

Object Storage Caching
~~~~~~~~~~~~~~~~~~~~~~

A :doc:`CDN <../networking/cdn>` or delivery proxy can cache copies of
objects in front of a bucket such as Amazon S3. For frequently downloaded
images, videos, releases, or other public files, a usable edge hit avoids
another origin read and transfer. The bucket remains the authoritative store.

.. figure:: assets/object-cache-versioning.svg
   :alt: The old asset URL still maps to the old cached bytes. A new asset URL
         uses a separate cache entry for the new bytes.
   :align: center
   :width: 100%
   :class: topic-infographic

   Publishing new bytes at a new URL gives the CDN a separate cache key.

Publish a changed object at a new content-hashed or versioned path, then
update the links that point to it. Keep old objects available while clients
can still reference those paths. When a URL must stay fixed, choose a TTL
based on acceptable staleness or invalidate that URL at the edge. Edge
invalidation leaves existing browser copies subject to their own policy.
See `CloudFront file versioning <https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/UpdatingExistingObjects.html>`__.

For large files, verify range requests and cacheable size limits with your
delivery provider. For private downloads, use a delivery policy that checks
authorization even on a cache hit, such as CloudFront signed URLs. Verify
that a repeated public download is served from the edge and that an
unsigned request for a warmed private object is denied. See the CloudFront
documentation for
`range requests <https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/RangeGETs.html>`__
and `signed URLs <https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html>`__.

Access, lifecycle, and recovery
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Keep buckets private by default. Use identity-based policies for application
access and short expirations for pre-signed URLs. Avoid placing credentials or
private user data in object keys, since keys may appear in logs and support
tools. Apply lifecycle rules for retention or storage-class changes only when
they match the product's recovery and access requirements.

Provider durability, replication, versioning, and deletion behavior depend on
the service and configuration. Replication improves availability or regional
access but does not replace an independent backup or restore test. See
:doc:`data management and disaster recovery <../devops/backup_recovery>` and
:doc:`Amazon S3 operations <../devops/aws/s3>` for operational guidance.

.. _system-design-rate-limiting-overview:

Rate Limiting
-------------

For the complete architectural guide, multi-tier defense topology, algorithm comparisons, and Redis distributed implementations, see the canonical guide: :doc:`rate_limiting`.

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

Rate limits enforce a quota for a caller or operation. Throttling may delay or
queue excess work when the queue is bounded. Load shedding protects a
near-saturated service by rejecting lower-priority work so essential requests
retain capacity; it is a system-wide overload policy, not a per-client quota.

Consistency and Failure Boundaries
-----------------------------------

Choose consistency per operation. A stale product description may be acceptable;
an inventory reservation needs protection against concurrent overselling.
Document the source of truth, transaction boundary, replica lag tolerance, and
what happens when a dependency is unavailable.

CAP theorem during a network partition
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The CAP theorem describes a trade-off for distributed data systems when a
network partition prevents some nodes from communicating. During that
partition, a system cannot guarantee both:

* **Consistency (C):** operations behave as if there were one up-to-date copy
  of the data (linearizable consistency).
* **Availability (A):** each request to a non-failing node receives a response,
  even if the response may not contain the latest write.

Partition tolerance (P) means the system continues to operate despite lost or
delayed communication between nodes. A networked distributed system must plan
for partitions, so the practical choice during a partition is which operations
to reject or delay to preserve consistency and which operations may continue
with potentially stale or conflicting data. “CP” and “AP” are useful shorthand
for particular behaviors, not permanent labels that settle every operation or
failure mode. When nodes can communicate normally, the CAP trade-off does not
force a system to give up either goal.

The formal asynchronous read/write model is described in Gilbert and Lynch's
paper, `Brewer's Conjecture and the Feasibility of Consistent, Available,
Partition-Tolerant Web Services <https://www.cs.princeton.edu/courses/archive/spr22/cos418/papers/cap.pdf>`__.

.. figure:: assets/cap-partition-choice.svg
   :alt: Two data replicas lose communication during a network partition. A consistency-priority response waits or rejects an operation that cannot confirm the latest value; an availability-priority response continues locally but may return stale data or need to reconcile concurrent writes.
   :align: center
   :width: 100%
   :class: topic-infographic

   The CAP trade-off concerns affected operations while replicas cannot communicate.

For each important operation, specify the required consistency, the behavior
during a partition, and how conflicts or retries are handled. CAP is not a
substitute for choosing a database model or measuring latency; those decisions
also depend on the workload and the database's consistency controls.

.. _system-design-consistency-models:

Consistency Models
~~~~~~~~~~~~~~~~~~

Consistency describes what readers can observe after writes, especially when
data is copied across nodes. The exact guarantees and names vary by database;
verify them for the selected product and operation.

.. list-table:: Common consistency guarantees
   :header-rows: 1
   :widths: 22 42 36

   * - Model
     - Reader guarantee
     - Common trade-off
   * - Strong (linearizable)
     - A read after an acknowledged write observes that write or a later one,
       as if operations happened in one global order.
     - Coordination can add latency or reject work when nodes cannot agree.
   * - Eventual
     - Replicas may temporarily return older values, but converge if updates
       stop and propagation completes.
     - Supports availability and local reads at the cost of temporary
       inconsistency.
   * - Causal
     - Updates that depend on one another are observed in causal order (for
       example, a parent comment is always visible before a reply that
       references it); truly concurrent, unrelated updates need not have one
       global order.
     - Requires tracking causal relationships (such as version vectors or
       causal tokens) and does not provide global ordering for unrelated writes.
   * - Read-after-write (session)
     - A client sees its own completed write on subsequent reads in that
       session.
     - Does not guarantee that every client or replica sees the newest value.

Read-after-write behavior can be implemented by routing a session to the
writer, carrying a version token, or using a database feature with the needed
guarantee. Affinity alone is not enough if the selected replica can still lag.
Choose consistency for each operation: a social feed may tolerate staleness,
while a balance or inventory reservation may require a stronger read and
write path.

Availability, reliability, and fault tolerance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These terms describe related but different properties:

* **Availability** is the proportion of time a service meets its defined
  response criteria. A service returning incorrect results may be reachable
  but still fail the service objective.
* **Reliability** is the ability to perform correctly over a period of use,
  including avoiding failures and data loss.
* **Fault tolerance** is the ability to keep providing an agreed level of
  service when specified components fail. It depends on the failure scenarios
  the design intends to survive.

Availability is often expressed as a percentage. For a continuously measured
365-day year, the approximate downtime budget is:

.. list-table:: Approximate annual downtime budgets
   :header-rows: 1
   :widths: 35 65

   * - Availability target
     - Downtime in a 365-day measurement year
   * - 99%
     - 3 days, 15 hours, 36 minutes
   * - 99.9%
     - 8 hours, 45 minutes, 36 seconds
   * - 99.99%
     - 52 minutes, 34 seconds
   * - 99.999%
     - 5 minutes, 15 seconds

Compute availability as available time divided by total measured time. The
actual objective depends on the service's measurement window, included
operations, maintenance policy, and error budget. Redundancy can use an
active-passive standby or active-active instances; both require a safe way to
handle shared state and prevent conflicting ownership during failover. Each
dependency and shared control plane can still be a single point of failure.
Define the failure domains to tolerate, keep enough spare capacity after a
failure, and test the failover and restore procedures. Graceful degradation
can preserve essential operations when optional functions such as
recommendations or analytics are unavailable. See :doc:`observability
<../devops/observability>` for signals that help detect service degradation.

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

Services coordinate using three primary communication modes: **synchronous**
request-response calls (REST, gRPC) when an immediate result is required,
**asynchronous** point-to-point message queues (RabbitMQ, Amazon SQS) to buffer
and smooth background work, and **event-driven** publish/subscribe or streaming
backbones (Apache Kafka, Amazon SNS, EventBridge) when multiple independent
consumers react to domain events. Choose service boundaries and communication
styles using the guides below:

.. toctree::
   :maxdepth: 1

   architecture_patterns
   event_driven_systems
   microservices

Data and performance
--------------------

.. toctree::
   :maxdepth: 1

   database
   caching
   redis
   rate_limiting

Interfaces, reliability, and security
-------------------------------------

After choosing component and data boundaries, refine the
:doc:`API contract <../backend/rest_api_design_patterns>`, define
:doc:`authentication and authorization <../authentication/index>`, and use the
:doc:`shipping checklist <../backend/shipping_checklist>` to review failure
handling, security, observability, and recovery. Revisit the requirements
when a design trade-off changes a promised behavior or quality target.

.. _learning-and-reference:

Synthesis and practice
----------------------

Review foundational architectural patterns in
:doc:`Architecture Patterns <architecture_patterns>`, master
the :doc:`System Design Core Concepts <system_design_concepts>` matrix,
and practice system design trade-offs:

.. toctree::
   :maxdepth: 1

   backend_and_system_design_topics

Related Guides
--------------

- :doc:`System Design Core Concepts <system_design_concepts>`
- :doc:`System Design Roadmap <roadmap>`
- :doc:`Architecture Patterns <architecture_patterns>`
- :doc:`Microservices Architecture <microservices>`
- :doc:`Load balancing and reverse proxies <../networking/load_balancing>`
- :doc:`CDNs and edge caching <../networking/cdn>`
- :doc:`API fundamentals <../backend/api>`
- :doc:`Backend Development <../backend/index>`
