.. _system-design-core-concepts:

===========================
System Design Core Concepts
===========================

.. figure:: assets/system-design-concepts-cheat-sheet.svg
   :alt: Architectural reference matrix categorizing thirteen foundational system design concepts across compute scaling, edge routing, communication, distributed data consistency, and database indexing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Thirteen foundational distributed systems building blocks: intuition, mechanisms, and architectural trade-offs.

Overview
--------

Designing large-scale software systems requires balancing competing quality
attributes: latency, throughput, availability, consistency, durability, and
operational cost. There are no "free" solutions in distributed architecture—every
pattern trades one resource or guarantee to optimize another.

This guide provides a structured, visual reference for **13 foundational system
design concepts**. Each concept is analyzed through a consistent **7-part
evaluation framework**:

1. **Problem Statement**: The operational bottleneck or scaling ceiling that makes
   the concept necessary.

2. **Real-Life Analogy**: A physical, intuitive metaphor that anchors the concept.

3. **Architecture & Diagram**: How the mechanism works in production software,
   illustrated with technical infographics.

4. **Engineering Trade-offs**: What capacity, consistency, or simplicity is
   sacrificed to achieve the benefit.

5. **Architectural Deep Dive**: Practical engineering scenario with an
   authoritative, production-grade technical analysis.

6. **Real-World Adoption**: Production systems (e.g., Netflix, DynamoDB, Discord,
   Slack) that rely on this pattern.

7. **Common Architectural Pitfall**: The subtle anti-pattern, myth, or trap that
   engineers frequently encounter.

Follow this guide alongside the comprehensive :doc:`System Design Roadmap <roadmap>`
and the canonical :doc:`System Design Architecture Guide <system_design>`.

.. contents:: Table of Contents
   :local:
   :depth: 2

---

.. _system-design-cheat-sheet:

System Design Architectural Matrix
----------------------------------

Use this quick-reference matrix for rapid review of core mechanisms and trade-offs
before architectural design reviews or production system implementations.

.. list-table:: Core Concepts Architectural Summary
   :header-rows: 1
   :widths: 18 24 28 30

   * - Concept
     - Core Mechanism
     - Primary Benefit
     - Key Trade-off / Cost
   * - **1. Scalability**
     - Vertical scale-up vs. horizontal scale-out
     - Accommodates 100x traffic surges
     - Scale-up hits hardware limits; scale-out requires distributed coordination
   * - **2. Latency vs. Throughput**
     - Time per request vs. requests per second
     - Balances speed of single ops with bulk capacity
     - Batching raises throughput but increases individual request latency
   * - **3. Capacity Estimation**
     - Back-of-the-envelope power-of-10 math
     - Sizes IOPS, storage, memory, and network scale
     - Approximates order of magnitude; ignores fine-grained edge variations
   * - **4. CAP Theorem**
     - Consistency vs. Availability during partitions
     - Defines operational guarantees during network splits
     - Physical network partitions force choosing between stale reads or service errors
   * - **5. Consistency Models**
     - Strong, causal, and eventual ordering guarantees
     - Synchronous locks vs. causal tokens vs. async convergence
     - Strong adds sync latency; causal tracks dependencies; eventual allows stale reads
   * - **6. DNS Resolution**
     - Hierarchical domain-to-IP resolution with TTL
     - Decouples memorable domain names from IP routing
     - Caching improves speed, but delays IP change propagation during failover
   * - **7. Content Delivery Networks**
     - Edge Point of Presence (PoP) asset caching
     - Slashes TTFB for geographically distant users
     - Cache invalidation complexity; egress bandwidth provider costs
   * - **8. Load Balancing**
     - Active traffic distribution & health probes
     - Eliminates single server saturation & failover
     - Balancer itself becomes an SPOF without active-passive failover pairs
   * - **9. API Gateways**
     - Unified reverse proxy for auth, limits & routing
     - Centralizes edge policies; hides microservice topology
     - Risks becoming an operational bottleneck if overloaded with business logic
   * - **10. Rate Limiting**
     - Token bucket / leaky bucket quota enforcement
     - Protects backend services from abuse and DDoS
     - Overly strict quotas or coarse IP keys risk blocking legitimate users
   * - **11. Real-Time Communication**
     - Short polling vs. WebSockets vs. SSE
     - Instant server-to-client event propagation
     - Persistent connections consume server sockets, memory, and file descriptors
   * - **12. SQL vs. NoSQL**
     - Relational ACID vs. workload-specific stores
     - Matches storage engine to query access pattern
     - SQL provides ACID joins; NoSQL trades joins for horizontal partition scale
   * - **13. Database Indexing**
     - Balanced B-Tree traversal vs. full table scans
     - Accelerates read queries from O(N) to O(log N)
     - Degrades write throughput; inflates storage and memory buffer consumption

---

.. _concept-scalability:

1. Scalability: Scale Up vs. Scale Out
--------------------------------------

.. figure:: assets/vertical-vs-horizontal-scaling.svg
   :alt: Animated comparative diagram showing single-server saturation, vertical scaling to a larger machine with hardware limits, and horizontal scaling across elastic instance pools behind a load balancer.
   :align: center
   :width: 100%
   :class: topic-infographic

   Vertical scaling upgrades machine hardware; horizontal scaling adds coordinated instances behind a load balancer.

Problem Statement
~~~~~~~~~~~~~~~~~

An application experiences a 100x traffic surge. CPU utilization reaches 100%,
RAM is exhausted, and incoming requests queue up, resulting in connection timeouts
and service outages.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A busy restaurant with a long line of hungry patrons can either buy an enormous
industrial stove (vertical scale-up) or open multiple cooking stations and hire
additional chefs (horizontal scale-out).

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **Vertical Scaling (Scale-Up)**: Replaces the existing server with a larger virtual
  machine or bare-metal host featuring more CPU cores, faster clocks, larger RAM, and
  higher NVMe disk throughput. No application code changes are required.

- **Horizontal Scaling (Scale-Out)**: Adds multiple identical application server instances
  behind a :doc:`load balancer <../networking/load_balancing>`. Incoming HTTP requests are
  distributed across instances. Servers must be stateless; user session state is externalized
  into a shared cache (such as :doc:`Redis <redis>`) or a database cluster.

- **Auto Scaling (Elastic Capacity)**: Automatically adds or removes instances based on
  observed metrics such as CPU utilization (e.g., ``CPU > 70%``), memory pressure, request
  rate, or queue depth. Tools such as **AWS Auto Scaling** and **Kubernetes Horizontal Pod
  Autoscaler (HPA)** handle unpredictable traffic spikes (flash sales, product launches) while
  reclaiming idle capacity during quiet hours. See :ref:`system-design-auto-scaling` and
  :doc:`../devops/aws/elastic_load_balancing_and_auto_scaling`.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

A bigger machine is straightforward to deploy and requires zero distributed coordination,
but physical hardware ceilings make scaling exponentially expensive, and the server remains
a Single Point of Failure (SPOF). Adding multiple machines provides theoretically boundless
capacity and high fault tolerance, but requires load balancers, service discovery, stateless
application architecture, and distributed monitoring.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *When is one bigger server good enough, and when must you switch to horizontal scaling?*

**Analysis**: One bigger server is preferred when traffic is predictable, database transactions
require strict ACID serialization without distributed locking overhead, and team operational
bandwidth is limited. Early-stage startups and internal administrative tools often scale
vertically to hundreds of thousands of users before the cost curve steepens. Switch to
horizontal scaling when the maximum available single cloud instance size is approaching
saturation, when high availability SLAs require survivability across hardware failures, or
when traffic experiences unpredictable bursty spikes that require elastic auto-scaling.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Netflix, Google Borg, and Kubernetes clusters horizontally scale compute across tens of
thousands of container instances worldwide.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defaulting to microservices and Kubernetes clusters on day one. Premature horizontal scaling
introduces distributed network latency, deployment complexity, and consistency bugs long
before single-machine performance limits are ever reached.

---

.. _concept-latency-vs-throughput:

2. Latency vs. Throughput
-------------------------

.. figure:: assets/latency-hierarchy-and-throughput.svg
   :alt: Comparative architectural diagram of the computer latency hierarchy from CPU cache to global network RTT, alongside the highway metaphor contrasting request duration with aggregated capacity.
   :align: center
   :width: 100%
   :class: topic-infographic

   Latency measures individual request duration; throughput measures aggregate processing volume.

Problem Statement
~~~~~~~~~~~~~~~~~

Engineers often describe a system as "fast", but that single term conflates two
contradictory performance characteristics: how long a single operation takes versus
how many total operations the system can process concurrently.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A highway. *Latency* is the time it takes for one car to travel from City A to City B
(e.g., 45 minutes). *Throughput* is the total volume of cars passing beneath an overhead
toll gantry per hour (e.g., 4,000 cars/hour).

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

The Latency Numbers Every Programmer Must Know:

.. list-table:: Physical Latency Hierarchy
   :header-rows: 1
   :widths: 35 25 40

   * - Operation
     - Typical Latency
     - Architectural Consequence
   * - L1 CPU Cache Reference
     - ~0.5 ns
     - Kept inside processor core registers.
   * - Main Memory (RAM) Read
     - ~100 ns
     - High-speed baseline for :doc:`Redis caching <redis>`.
   * - NVMe SSD Random 4KB Read
     - ~150 microseconds
     - 1,500x slower than RAM; primary database storage.
   * - Same-Datacenter Round Trip
     - ~500 microseconds
     - Network hop between application server and database.
   * - Mechanical Disk 1MB Seek
     - ~20 ms
     - 200,000x slower than RAM; mechanical arm seek penalty.
   * - Transatlantic RTT (US to EU)
     - ~150 ms
     - Physical speed of light in fiber; dominates global web requests.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Batching raises throughput by amortizing connection handshakes, disk sync calls, and
packet header overhead across many operations. However, batching increases latency because
individual operations must wait in an in-memory queue until the batch window expires or
fills up.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Why keep frequently accessed data in RAM instead of reading from high-speed NVMe SSDs?*

**Analysis**: Although modern NVMe SSDs read data in microseconds, main memory (RAM) responds
in nanoseconds—three orders of magnitude (1,000x to 10,000x) faster. Under heavy load
(e.g., 50,000 requests per second), waiting 150 microseconds per query saturates kernel
I/O queues and exhausts thread pools, whereas reading from RAM in 100 ns avoids OS kernel
system call context switches entirely.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Redis and Memcached store hot application state in memory to guarantee sub-millisecond
read latency. Apache Kafka batches disk writes and network packets to achieve millions of
messages per second throughput.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Assuming that high throughput implies low latency. A system processing 100,000 requests/sec
can still suffer from unacceptable 5-second tail (p99) latency if requests are stalled in
a deep queue behind a slow database lock.

---

.. _concept-back-of-envelope:

3. Back-of-the-Envelope Estimation
----------------------------------

.. figure:: assets/capacity-estimation-traffic-steps.svg
   :alt: Worked capacity planning calculation transforming daily active users and request rates into average and peak requests per second, showing how average metrics hide traffic bursts.
   :align: center
   :width: 100%
   :class: topic-infographic

   Convert product usage metrics into average and peak requests per second to identify infrastructure constraints.

Problem Statement
~~~~~~~~~~~~~~~~~

You cannot design an architecture for a scale you have not quantified. Without estimation,
you risk either over-engineering a simple internal tool into an expensive distributed
cluster, or building an architecture that collapses on day one.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

Planning a wedding banquet. You must calculate guest headcounts, meals per person, and
drink volume before booking a hall, renting chairs, or ordering catering.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **The 24-Hour Math Trick**: There are 86,400 seconds in a day. For back-of-the-envelope
  math, round aggressively to 100,000 s (10^5 s) or 86,000 s to simplify mental arithmetic.

- **Worked Traffic Example**: 100 million users x 10 requests/day = 1 billion requests/day.
  1 billion / 86,400 s is approximately 11,574 requests/sec (about 12,000 QPS average).
  Peak QPS using a 3x multiplier = 12,000 x 3 = 36,000 QPS.

- **Storage Sizing**: If each request generates a 2 KB log record:
  10^9 requests/day x 2 KB = 2 TB/day, which totals approximately 730 TB/year.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Aggressive rounding sacrifices fine-grained precision in exchange for rapid architectural
clarity. Being roughly right in 60 seconds beats being precisely right after three days of
spreadsheet modeling.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *How much storage capacity is required to store 5 years of user photos for a social platform?*

**Analysis**: State assumptions explicitly: Assume 500 million daily active users (DAU), where
10% post 1 photo daily (50M photos/day). Assume average compressed photo size is 2 MB.
Daily storage = 50M x 2 MB = 100 TB/day. Annual storage = 100 TB x 365 = ~36.5 PB/year.
Five-year storage = 36.5 x 5 = ~182.5 PB. Factoring in 3x cross-region replication, thumbnails,
and metadata indexes requires approximately 600 PB of raw :ref:`object storage <system-design-object-storage>`.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Infrastructure leads and site reliability engineers use back-of-the-envelope estimation
before capacity planning, budget allocation, and cloud provider contract negotiations.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Calculating numbers down to multiple decimal places (e.g., "11,574.074 requests/sec").
Architectural decisions depend on order-of-magnitude intuition (10K QPS vs. 1M QPS),
not arithmetic precision.

---

.. _concept-cap-theorem:

4. The CAP Theorem
------------------

.. figure:: assets/cap-partition-choice.svg
   :alt: Diagram of two database replicas separated by an active network partition, illustrating the trade-off between refusing operations for consistency or responding locally for availability.
   :align: center
   :width: 100%
   :class: topic-infographic

   When network partitions disconnect distributed nodes, systems choose between strong consistency or high availability.

Problem Statement
~~~~~~~~~~~~~~~~~

In a distributed database running across multiple servers, the physical network connecting
those machines will eventually fail (switches crash, fiber cables are cut, or GC pauses
prevent heartbeat responses). When communication breaks, how should nodes handle incoming traffic?

Real-Life Analogy
~~~~~~~~~~~~~~~~~

Two branch offices of a bank lose their telephone connection during a storm. If a customer
enters Branch A to withdraw money, the teller can either:

1. *Refuse the withdrawal* until the phone line is restored to avoid an overdraft (Consistency).

2. *Hand over the cash* using the customer's last-known balance, risking that the customer
   already withdrew funds at Branch B (Availability).

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **C (Consistency)**: Every read receives the most recent write or an error.

- **A (Availability)**: Every non-failing node returns a successful response (without error),
  though the data may be stale.

- **P (Partition Tolerance)**: The system continues operating despite arbitrary dropped or delayed
  network packets between nodes.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Because network partitions (P) are physical inevitabilities in distributed computing, you
cannot choose "CA" in a networked system. When a partition occurs, an architecture must
choose between **CP** (rejecting or delaying writes to guarantee data correctness) or **AP**
(accepting writes and serving reads locally, accepting transient inconsistency).

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Should an e-commerce checkout and payment system prioritize Consistency or Availability?*

**Analysis**: Financial payment ledgers and inventory reservation systems must prioritize
**Consistency (CP)**. Selling the same concert seat or withdrawing funds twice causes financial
loss and legal liability. However, e-commerce shopping carts (as pioneered by Amazon Dynamo)
often prioritize **Availability (AP)**: users must always be able to add items to their cart
even during data center splits; concurrent additions are reconciled later using conflict-free
replicated data types (CRDTs) or last-write-wins rules.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Apache Cassandra, DynamoDB, and Couchbase are AP-focused databases. Google Spanner, Apache
HBase, and ZooKeeper/Etcd are CP-focused distributed coordination systems.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Claiming a distributed database is "CA". If a database runs on more than one physical server
connected by a network, partition tolerance is mandatory. The only true CA systems are
single-node databases (like a standalone SQLite instance on a single machine).

---

.. _concept-consistency-models:

5. Consistency Models: Strong vs. Eventual
------------------------------------------

.. figure:: assets/strong-vs-eventual-consistency.svg
   :alt: Architectural comparison of Strong Consistency where synchronous locks guarantee immediate read freshness, versus Eventual Consistency where asynchronous replication introduces a transient window of stale reads.
   :align: center
   :width: 100%
   :class: topic-infographic

   Strong consistency guarantees linearizable reads; eventual consistency provides sub-millisecond writes and high availability.

Problem Statement
~~~~~~~~~~~~~~~~~

When a client updates a record in a distributed database, how quickly does that updated
value become visible to other clients reading from different replica nodes?

Real-Life Analogy
~~~~~~~~~~~~~~~~~

- **Strong Consistency**: A live television sports broadcast. Every viewer watching in
  different homes sees the goal at the exact same physical second.

- **Causal Consistency**: A threaded group conversation. Everyone sees a question before its
  reply (cause before effect), even if two unrelated side conversations arrive in different
  orders on different phones.

- **Eventual Consistency**: Word-of-mouth news. When an event happens, someone tells a friend,
  who tells another friend. Eventually everyone knows, but during the propagation period, people
  in different rooms hear the update at different times.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **Strong (Linearizable) Consistency**: When a client writes x = 5 to the leader, the leader
  synchronously replicates the change to a quorum of followers before returning 200 OK.
  Any subsequent read from any replica is mathematically guaranteed to return x = 5.

- **Causal Consistency**: Preserves the ordering of causally related operations (if write A
  leads to write B, every node observes A before B—for example, a comment always appears before
  its reply) using logical clocks, version vectors, or causal session tokens. Unrelated,
  concurrent writes may be observed in any order without global synchronization.

- **Eventual Consistency**: The leader accepts x = 5, returns 200 OK immediately, and
  enqueues the update for asynchronous background replication. During the replication window,
  a client reading from Follower B reads stale data (x = 4). Once replication catches up,
  all subsequent reads return x = 5.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Strong consistency prevents race conditions, dirty reads, and stale data, but introduces
cross-replica network round-trip latency on every write and reduces write availability if
follower nodes are sluggish. Causal consistency preserves logical cause-and-effect order
for conversations and collaborative state while remaining available during partitions, at the
cost of tracking causal metadata. Eventual consistency enables sub-millisecond write performance
and high availability, but forces client applications to tolerate transient staleness and
out-of-order updates.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *For a social media platform, how should bank balances, threaded comment replies, and follower counts choose consistency models?*

**Analysis**: System design requires choosing consistency *per operation*, not per application.
Bank account balances require **strong consistency** (or serializable transactions) because
stale reads lead to overdrafts. Threaded discussions and chat replies benefit from **causal
consistency** so a reply never renders before the parent comment it references, without paying
the latency cost of global linearizable locks. Follower counts, video view counters, and post
likes should use **eventual consistency**: if a follower count shows 1,420 instead of 1,421 for
two seconds, user experience is unaffected, and eventual consistency shields the database from
catastrophic write locking.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Amazon DynamoDB supports both models: developers can choose between *Eventually Consistent
Reads* (default, half the read cost) or *Strongly Consistent Reads* via an explicit API parameter.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Demanding strong consistency for every database table "just to be safe". Enforcing strong
consistency on high-velocity telemetry, analytics, and social metrics destroys system
throughput and creates unnecessary database bottlenecks.

---

.. _concept-dns:

6. Domain Name System (DNS)
---------------------------

.. figure:: ../networking/assets/dns-resolution-chain.svg
   :alt: A recursive resolver follows referrals from root and TLD nameservers to the authoritative nameserver.
   :align: center
   :width: 100%
   :class: topic-infographic

   On a cache miss, the resolver follows referrals to the authoritative nameserver.

Problem Statement
~~~~~~~~~~~~~~~~~

Computers, switches, and network routers route data packets using numeric IP addresses
(e.g., ``142.250.190.46`` or ``2607:f8b0:4005::``), but humans cannot easily memorize
random numeric strings.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

Your smartphone's contacts address book. You search for "Alice", tap her name, and the
phone automatically dials her 10-digit telephone number.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

1. The client browser checks its local cache and the operating system resolver cache.

2. If missing, it queries a recursive DNS resolver (e.g., ISP resolver or public resolver
   like Google ``8.8.8.8`` or Cloudflare ``1.1.1.1``).

3. The recursive resolver iteratively queries:

   - The **Root Nameserver** (identifies the ``.com`` Top-Level Domain server).
   - The **TLD Nameserver** (identifies the authoritative nameserver for ``example.com``).
   - The **Authoritative Nameserver** (returns the exact ``A`` or ``AAAA`` IP address record).

4. The resolver caches the record for the duration of its configured **Time-To-Live (TTL)**.

5. The client browser connects directly to the server IP over TCP/TLS.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Caching DNS records at the client, OS, resolver, and ISP levels makes domain lookups
lightning fast (often <1 ms for cached hits). However, high TTL values mean that when you
migrate servers or update DNS records, the changes take hours or days to propagate worldwide.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Explain what happens step-by-step when a user types a URL into a web browser.*

**Analysis**: Trace the request through the complete stack:

1. Parse the URL scheme, hostname, and port.

2. Perform DNS resolution (browser cache -> OS hosts file -> resolver -> Root/TLD/Authoritative).

3. Establish a TCP connection via the three-way handshake (SYN, SYN-ACK, ACK).

4. Negotiate TLS encryption (ClientHello, ServerHello, certificate validation, key exchange).

5. Send the HTTP request (e.g., ``GET / HTTP/2``).

6. Load balancer terminates TLS and forwards request to application backend.

7. Backend queries database/cache, renders payload, and streams HTTP response.

8. Browser parses HTML/CSS/JS, constructs DOM/CSSOM, and renders page.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Public anycast recursive resolvers (Cloudflare ``1.1.1.1``, Google ``8.8.8.8``), Amazon
Route 53, CoreDNS in Kubernetes clusters.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Setting DNS TTL to several days before performing an infrastructure migration. When traffic
must be cut over to a new data center or load balancer, cached DNS records continue routing
users to the decommissioned IP until the TTL expires.

---

.. _concept-cdn:

7. Content Delivery Networks (CDNs)
-----------------------------------

.. figure:: ../networking/assets/cdn-cache-decision-flow.svg
   :alt: Visual flow of CDN edge caching: client requests check edge node for cache key and freshness, returning cached assets on hit, or fetching from origin and buffering on miss.
   :align: center
   :width: 100%
   :class: topic-infographic

   CDNs cache static assets at globally distributed edge PoPs to serve content physically close to users.

Problem Statement
~~~~~~~~~~~~~~~~~

Fiber optic signals in transatlantic cables are bound by the speed of light. A user in Sydney
or Mumbai requesting assets from an origin server in Virginia experiences a minimum physical
network round-trip delay of 150 ms to 300 ms per asset.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A retail chain keeping popular products stocked in local neighborhood warehouses across
every city, rather than shipping every single item from one central factory across the ocean.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- A CDN consists of hundreds of **Points of Presence (PoPs)** distributed globally at internet
  exchange points (IXPs).

- Users are routed to their closest geographical PoP using **Anycast DNS** or latency-based routing.

- *Cache Hit*: If the requested static file (image, video chunk, CSS, JavaScript) is present
  and fresh in the edge cache, the CDN responds immediately (often in <15 ms).

- *Cache Miss*: The edge server proxies the request back to the central origin server, streams
  the response to the user, and caches a local copy for future users based on ``Cache-Control`` headers.

- *Edge Computing*: Beyond caching static files, edge platforms (**Cloudflare Workers**,
  **AWS Lambda@Edge**, **Fastly Compute**) run lightweight application logic close to the user—such
  as authentication token validation, geographic redirects, A/B testing, and personalization—cutting
  round-trips to the origin server. See :ref:`networking-edge-computing` in
  :doc:`CDNs and Edge Computing <../networking/cdn>`.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Dramatically lowers Time-To-First-Byte (TTFB) and shields origin servers from handling massive
bandwidth loads. However, managing cache invalidation when assets change is challenging, and
third-party CDN egress data transfer incurs significant operational costs.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *How does Netflix stream high-bitrate 4K video to hundreds of millions of concurrent global users without collapsing the public internet?*

**Analysis**: Netflix operates a dedicated custom CDN called **Open Connect**. Netflix manufactures
custom hardware storage appliances (Open Connect Appliances, or OCAs) and embeds them directly
inside thousands of local Internet Service Provider (ISP) data centers worldwide. During off-peak
night hours, Netflix proactively replicates popular movies to these local ISP appliances.
When a subscriber clicks play, 100% of the video bytes stream from inside their own ISP's local
network, completely bypassing transatlantic transit backbones.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Cloudflare, Fastly, Akamai, AWS CloudFront, and Netflix Open Connect.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Caching dynamic, personalized user data at the public edge without specifying ``Cache-Control: private``.
If an edge CDN caches an API response containing user account information, subsequent users
in the same city will receive another user's private data!

---

.. _concept-load-balancing:

8. Load Balancing
-----------------

.. figure:: ../networking/assets/load-balancer-traffic-distribution.svg
   :alt: Three-step diagram of load balancing showing single-server saturation, traffic distribution across an instance pool, and automated health checks bypassing an unhealthy node.
   :align: center
   :width: 100%
   :class: topic-infographic

   Load balancers distribute requests across instances and automatically bypass dead servers via health checks.

Problem Statement
~~~~~~~~~~~~~~~~~

A single server has finite CPU, memory, and network socket limits. Furthermore, servers
inevitably crash due to hardware faults, power failures, or kernel panics.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A restaurant host or maitre d'. As dinner guests enter the restaurant, the host directs
each party to whichever dining table is currently open and staffed, ensuring no single waiter
is overwhelmed while others stand idle.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- Sits between client traffic and the backend application cluster.

- **Routing Algorithms**:

  - *Round Robin*: Sends requests sequentially (1 -> 2 -> 3 -> 1).
  - *Least Connections*: Directs new traffic to the server with the fewest active TCP sockets.
  - *IP Hash / Consistent Hashing*: Hashes client IP to keep stateful users on the same server.
  - *Weighted Distribution*: Routes proportional traffic to more powerful hardware instances.

- **Health Probing**: The balancer periodically queries an endpoint (e.g., ``GET /healthz``).
  If a server returns non-200 or times out, the balancer immediately removes it from the pool.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Eliminates single-server bottlenecks and enables seamless rolling deployments and zero-downtime
failover. However, the load balancer itself can become a Single Point of Failure (SPOF) if only
one is deployed, and it introduces an extra network hop.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *What happens if the load balancer itself crashes, and how do you achieve high availability at the load balancing tier?*

**Analysis**: Deploy a redundant active-passive or active-active load balancer pair. Using
protocols like **VRRP** (Virtual Router Redundancy Protocol) with tools like **Keepalived**,
two load balancers share a single Virtual IP (VIP). The active balancer broadcasts periodic
heartbeats; if it crashes, the passive backup balancer detects the missing heartbeat within
milliseconds, assumes ownership of the VIP via Gratuitous ARP, and continues routing traffic
without client disruption. For global scale, combine this with DNS Anycast routing.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Nginx, HAProxy, Envoy Proxy, AWS Application Load Balancer (ALB), Google Cloud Traffic Director.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Storing session data (like shopping carts or login sessions) directly in server memory without
sticky sessions or centralized Redis session storage. If a user logs in on Server 1 and their
next click is routed to Server 2, they will appear logged out!

---

.. _concept-api-gateway:

9. API Gateways
---------------

.. figure:: assets/api-gateway-routing.svg
   :alt: Architectural request routing diagram showing web and mobile clients connecting to an API Gateway that applies TLS, auth, and rate limits before routing to downstream microservices.
   :align: center
   :width: 100%
   :class: topic-infographic

   An API Gateway serves as the single entry point for client requests, enforcing edge policies and routing traffic.

Problem Statement
~~~~~~~~~~~~~~~~~

In a microservices architecture with 50 separate services, client mobile applications would
need to discover IP addresses, negotiate TLS, handle authentication, and orchestrate calls
across 50 independent endpoints, exposing internal network topology to the public internet.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A luxury hotel reception desk. Guests don't hunt down the chef, the laundromat, or the
accounting office individually; they make all requests to the front desk concierge, who
routes the task to the appropriate internal department.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- Acts as a unified reverse proxy and policy enforcement point at the edge of the private VPC.

- **Centralized Cross-Cutting Concerns**:

  - *TLS Termination*: Decrypts incoming HTTPS traffic once at the edge.
  - *Authentication & Token Verification*: Validates JWTs or API keys before traffic enters the cluster.
  - *Path-Based Routing*: Directs ``/api/v1/users`` to User Service and ``/api/v1/orders`` to Order Service.
  - *Rate Limiting & Throttling*: Enforces per-client quotas at the perimeter.
  - *Request Aggregation*: Combines responses from multiple downstream microservices into one client payload.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Simplifies client code, shields internal network topology, and centralizes security controls.
However, the gateway must be engineered for extreme speed and high availability, as any
latency or downtime in the gateway degrades every downstream service.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Why should mobile and web clients not communicate directly with internal microservices over the public internet?*

**Analysis**: Calling internal microservices directly creates severe architectural liabilities:

1. *Chatty Network Round Trips*: Rendering a single mobile screen might require 6 separate HTTP
   calls across cellular networks with high latency.

2. *Tight Coupling*: If an internal service splits or changes protocols (e.g., from HTTP to gRPC),
   every distributed mobile app version must be updated.

3. *Expanded Attack Surface*: Every microservice must implement public TLS, public IP addresses,
   firewall rules, and token authentication.

4. *Protocol Mismatch*: Browsers and mobile devices communicate efficiently over HTTP/1.1 or
   HTTP/2, whereas internal services communicate over binary gRPC or Thrift.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Kong, AWS API Gateway, Netflix Zuul, Envoy, Apigee, Traefik.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Stuffing domain business logic, data validation, and database operations into the API Gateway.
Over-engineering the gateway turns it into an untestable, monolithic bottleneck that requires
coordinated redeployments whenever any downstream service changes.

---

.. _concept-rate-limiting:

10. Rate Limiting
-----------------

.. figure:: assets/rate-limiting-bucket-algorithms.svg
   :alt: Comparative diagram of Token Bucket and Leaky Bucket rate-limiting algorithms, showing token refills, burst capacity, and immediate HTTP 429 rejections.
   :align: center
   :width: 100%
   :class: topic-infographic

   Rate limiters enforce usage quotas to protect upstream systems from abuse, scraping, and resource exhaustion.

Problem Statement
~~~~~~~~~~~~~~~~~

Malicious bots, web scrapers, brute-force credential stuffers, or misconfigured client retry
loops can flood an API with thousands of requests per second, starving legitimate users and
crashing backend databases.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

A subway turnstile or club bouncer. Regardless of how many people gather outside the entrance,
the turnstile admits only one passenger per swipe every few seconds.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **The Token Bucket Algorithm**:

  - A bucket holds a maximum capacity of B tokens (e.g., 10 tokens).
  - Tokens are refilled at a constant rate of R tokens per second (e.g., +1 token/s).
  - Each incoming request must consume 1 token.
  - If tokens are available, the request passes through (*Allowed*).
  - If the bucket is empty, the request is rejected immediately with an **HTTP 429 Too Many Requests**
    response and a ``Retry-After: <seconds>`` header.

  - *Burst Tolerance*: If the system is idle, the bucket fills to 10 tokens, allowing an immediate
    burst of 10 requests without rejection.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Protects upstream system stability and prevents denial-of-service outages. However, setting
thresholds too strictly blocks legitimate users, and distributed rate limiting across multiple
servers introduces cache lookup latency.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *How do you implement consistent rate limiting across an auto-scaled cluster of 50 application servers?*

**Analysis**: Local in-memory rate limiting fails across clustered instances because a client
hitting different servers behind a load balancer receives 50x the intended quota. Implement
distributed rate limiting using a centralized in-memory store like **Redis**: Execute an atomic
**Redis Lua script** using the Token Bucket or Sliding Window Log algorithm. The Lua script
executes atomically on the Redis server, updating the token count and last-refill timestamp
in a single round-trip without race conditions or distributed locking overhead.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Public APIs worldwide, including GitHub API (5,000 req/hr), Stripe, Cloudflare Rate Limiting,
and Twitter/X API.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rate limiting purely by client IP address. Thousands of corporate users, university campus
networks, and mobile carriers share a single outbound NAT gateway IP. Limiting by IP alone
will accidentally throttle an entire enterprise when one employee runs a scraper! Rate limit
by authenticated API Key or User ID where possible.

---

.. _concept-realtime:

11. Real-Time Communication: Polling, WebSockets, and SSE
---------------------------------------------------------

.. figure:: assets/realtime-communication-models.svg
   :alt: Architectural comparison of Short Polling with repetitive empty responses, persistent full-duplex WebSockets, and unidirectional Server-Sent Events over HTTP.
   :align: center
   :width: 100%
   :class: topic-infographic

   Select real-time protocols based on whether communication requires bidirectional duplex framing or unidirectional streaming.

Problem Statement
~~~~~~~~~~~~~~~~~

Standard HTTP is client-driven (request-response). The server cannot push data to the client
when new events occur (e.g., an incoming chat message, a real-time stock price change, or an
AI token stream).

Real-Life Analogy
~~~~~~~~~~~~~~~~~

- **Short Polling**: Checking your physical mailbox every 60 seconds: "Any mail? No. Any mail? No."

- **WebSockets**: An active telephone call. Both people hold the line open and can talk or
  listen simultaneously at any moment.

- **Server-Sent Events (SSE)**: A car radio. The radio station broadcasts music and news
  downstream to your speakers continuously, but you cannot talk back through the car antenna.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Real-Time Protocol Comparison
   :header-rows: 1
   :widths: 20 25 25 30

   * - Mechanism
     - Transport / Protocol
     - Direction
     - Best Use Case
   * - **Short Polling**
     - Repeated HTTP GET
     - Client-initiated
     - Rare updates, legacy systems, simple background jobs.
   * - **Long Polling**
     - HTTP request held open
     - Server holds connection
     - Fallback transport when WebSockets are blocked.
   * - **WebSockets**
     - Persistent TCP socket (``ws://``)
     - **Bidirectional (Full Duplex)**
     - Real-time multiplayer games, collaborative docs, chat.
   * - **Server-Sent Events**
     - Standard HTTP/2 (``text/event-stream``)
     - **Unidirectional (Server -> Client)**
     - LLM token streaming (ChatGPT), live sports, stock tickers.

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Persistent connections (WebSockets and SSE) eliminate polling latency and header overhead,
but holding open tens of thousands of idle connections consumes server memory, file descriptors,
and requires stateful connection management across load balancers.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *How would you architect the messaging transport for a WhatsApp-style chat application versus an LLM chat application like ChatGPT?*

**Analysis**: A WhatsApp chat application requires **WebSockets** because communication is
strictly bidirectional: clients must send outgoing messages, typing indicators, and read
receipts while receiving incoming messages instantly over the same persistent channel.
In contrast, an LLM chatbot (like ChatGPT or Claude) should use **Server-Sent Events (SSE)**:
the user sends a prompt via a standard HTTP POST request, and the server streams the generated
tokens back over a unidirectional ``text/event-stream`` channel. SSE runs over standard HTTP/2,
traverses corporate firewalls seamlessly, and provides built-in browser auto-reconnection.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Slack and Discord use WebSockets for instant chat. ChatGPT, GitHub Copilot, and financial
stock feeds use Server-Sent Events.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Using WebSockets for simple unidirectional server updates (like dashboard notifications or
stock tickers). WebSockets do not support native HTTP multiplexing, do not auto-reconnect
out of the box, and require custom ping/pong heartbeat logic.

---

.. _concept-sql-vs-nosql:

12. SQL vs. NoSQL Databases
---------------------------

.. figure:: assets/sql-vs-nosql-database-paradigms.svg
   :alt: Comparative infographic of relational SQL tables, joins, and ACID transactions contrasted against NoSQL key-value, document, wide-column, and graph paradigms.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relational SQL models excel at structured relationships and ACID joins; NoSQL models optimize specific access patterns.

Problem Statement
~~~~~~~~~~~~~~~~~

Data structures and query patterns vary widely across domains. A strict relational schema
with multi-table joins works well for banking ledgers, but struggles under extreme write
velocities, high-dimensional document hierarchies, or distributed graph traversals.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

- **SQL Database**: An accounting spreadsheet with strict, predefined column types, mandatory
  foreign key validation, and relational integrity.

- **NoSQL Database**: A filing cabinet of flexible manila folders. Each folder can contain
  different documents with varying fields, nested sub-items, and dynamic structures.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- **Relational (SQL)**: Stores data in fixed tables with rows and columns. Relies on structured
  schemas, relational joins, and strict **ACID transactions** (Atomicity, Consistency, Isolation,
  Durability). Examples: PostgreSQL, MySQL.

- **NoSQL Paradigms**:

  - *Key-Value*: Ultra-fast point lookups by primary key (Redis, DynamoDB).
  - *Document*: Stores semi-structured JSON documents with nested data (MongoDB, Couchbase).
  - *Wide-Column*: High-write-throughput append-only distributed storage (Apache Cassandra, ScyllaDB).
  - *Graph*: Optimizes relationship traversals across nodes and edges (Neo4j, Amazon Neptune).

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

SQL provides ironclad ACID guarantees and powerful ad-hoc querying via joins, but horizontal
sharding across hundreds of machines is operationally complex. NoSQL enables seamless horizontal
partitioning and flexible schemas, but sacrifices cross-table ACID joins and referential
integrity constraints.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Which database would you select for a social media messaging platform like Discord or Slack, and why?*

**Analysis**: Use a **hybrid polyglot persistence** architecture:

1. *Relational Database (PostgreSQL)*: Store user profiles, authentication credentials, guild/channel
   metadata, and payment subscriptions where relational constraints and ACID transactions are paramount.

2. *Wide-Column NoSQL Database (Cassandra / ScyllaDB)*: Store chat message history. Chat messages
   are write-heavy, immutable once posted, partitioned naturally by ``channel_id``, and sorted by
   timestamp. A wide-column store provides linear horizontal write scaling across petabytes of
   messages without table join overhead.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

Instagram started entirely on PostgreSQL; Discord famously migrated billions of chat messages
from MongoDB to Cassandra and later to ScyllaDB.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Believing the myth that "SQL cannot scale and NoSQL is always faster". Modern relational
databases (like PostgreSQL with read replicas, sharding, and connection pooling) routinely
handle millions of users. Select databases based on data access patterns and relationship
complexity, not unfounded scaling anxiety.

---

.. _concept-indexing:

13. Database Indexing
---------------------

.. figure:: assets/database-indexing-scan-vs-btree.svg
   :alt: Visual diagram showing sequential full table scan (O(N)) scanning every disk page versus a B-Tree index traversal (O(log N)) pinpointing records in 3 page reads.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database indexes transform linear full table scans into logarithmic tree traversals, balancing read speed against write cost.

Problem Statement
~~~~~~~~~~~~~~~~~

In a database table with 100 million rows, finding a single user record with
``SELECT * FROM users WHERE email = 'alice@example.com'`` forces the database engine to inspect
every single disk page sequentially from beginning to end (a **Full Table Scan**), taking minutes
and consuming massive disk I/O.

Real-Life Analogy
~~~~~~~~~~~~~~~~~

The alphabetical index at the back of a 1,200-page medical textbook. Instead of reading the
entire book page-by-page to find "Penicillin", you flip to the back index, see "Penicillin ... Page 842",
and jump directly to the target page.

Architecture & Diagram
~~~~~~~~~~~~~~~~~~~~~~

- Most relational databases (PostgreSQL, MySQL InnoDB) use **B+Tree** index structures.

- A B+Tree is a self-balancing, multi-way search tree with high branching factors (fan-out).

- *Tree Navigation*:

  1. The query checks the **Root Node** in memory (``O(1)``).

  2. Follows the key range pointer to the appropriate **Intermediate Node**.

  3. Reaches the target **Leaf Node**, which contains a direct pointer to the table's physical
     heap disk page (or clustered primary key).

  4. *Efficiency*: In a B+Tree of height 3 or 4, the database locates 1 specific record among
     100,000,000 rows using only **3 to 4 disk page reads**, dropping query latency from
     45,000 ms to under 1 ms!

Engineering Trade-offs
~~~~~~~~~~~~~~~~~~~~~~

Indexes deliver astronomical read speed improvements, but every ``INSERT``, ``UPDATE``, and
``DELETE`` must synchronously update the B-Tree structure, acquire page locks, and rebalance nodes.
Furthermore, secondary indexes consume valuable disk space and memory buffer cache pools.

Architectural Deep Dive & Practical Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Practical Scenario**: *Why should you not create an index on every single column in your database tables?*

**Analysis**: Creating indexes on every column causes three severe production failures:

1. *Write Amplification*: A table with 10 indexes must perform 10 separate synchronous tree
   updates for every single inserted or updated row, drastically reducing write throughput.

2. *Buffer Pool Exhaustion*: Database performance relies on keeping active index pages in the
   RAM buffer cache (e.g., PostgreSQL shared buffers). Bloated indexes evict data pages,
   forcing the engine to read from physical disk.

3. *Index Maintenance Overhead*: Unused indexes increase database backup sizes, slow down schema
   migrations, and cause optimizer confusion during query execution planning.

Real-World Adoption
~~~~~~~~~~~~~~~~~~~

PostgreSQL, MySQL InnoDB, Oracle, SQLite, and Microsoft SQL Server all default to B+Tree
indexes for primary and secondary keys.

Common Architectural Pitfall
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Indexing columns with very low cardinality (e.g., an ``is_active`` boolean flag with only
2 possible values). The query planner will recognize that half the table matches the value
and will bypass the index to perform a full table scan anyway! Use partial/filtered indexes
(e.g., ``WHERE is_active = true``) instead.

---

.. _concept-knowledge-check:

Knowledge Check: Scenario Practice
-----------------------------------

Test your architectural intuition with these three real-world scenario questions:

Scenario 1: Global Asset Latency
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario**: Users in Brazil report that your web application's product catalog images and
video previews load very slowly, even though users in North America experience sub-second load times.
Your application and database run in an AWS data center in Virginia (``us-east-1``).

- **Architectural Solution**: Deploy a **Content Delivery Network (CDN)** with Points of Presence
  (PoPs) across South America (e.g., São Paulo and Rio de Janeiro).

- **Engineering Reasoning**: The delay is caused by fiber propagation latency across transatlantic
  cables (~160 ms round-trip time). By caching static product images at edge PoPs, subsequent
  image requests are terminated locally within Brazil (<15 ms latency), reducing bandwidth
  costs and completely shielding the Virginia origin server.

Scenario 2: Traffic Surge & Bot Flood
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario**: A rogue scraping bot floods your public product search API with 15,000 requests per
second, causing database CPU utilization to hit 100% and timing out legitimate search requests.

- **Architectural Solution**: Implement **Distributed Rate Limiting (Token Bucket algorithm)**
  at the **API Gateway** tier, backed by an in-memory **Redis** cluster.

- **Engineering Reasoning**: Unauthenticated or client-specific quotas must be enforced at the
  perimeter before traffic reaches database connection pools. Rejecting abusive traffic immediately
  with an **HTTP 429 Too Many Requests** response costs virtually zero backend compute and preserves
  database availability for legitimate customers.

Scenario 3: Financial Balances vs. Social Metrics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Scenario**: You are architecting a digital banking application that allows peer-to-peer money
transfers and social feed activity updates (likes and status comments). Which consistency model
should each subsystem use?

- **Architectural Solution**:

  - *Core Banking Ledger*: **Strong Consistency** (linearizable, serializable ACID transactions).
  - *Social Feed & Likes*: **Eventual Consistency** (asynchronous replication).

- **Engineering Reasoning**: Financial balances cannot tolerate stale reads or split-brain race
  conditions; double-spending and unauthorized overdrafts must be strictly prevented through
  synchronous verification. Conversely, if a like counter takes 2 seconds to catch up across
  followers, no business harm occurs, and eventual consistency allows the social feed to handle
  massive concurrent write surges.

---

.. _concept-related-guides:

Related Guides
--------------

- :doc:`System Design Architecture Guide <system_design>` — End-to-end distributed system boundaries,
  capacity sizing, and scaling strategies.

- :doc:`System Design Roadmap <roadmap>` — The 4-phase, 20-milestone engineering curriculum from
  fundamentals to advanced distributed consensus.

- :doc:`Backend Concurrency and Synchronization <../backend/concurrency>` —
  Hardware time-slicing, mutexes, semaphores, CAS, thread pools, event loops, optimistic locking, and distributed fencing tokens.

- :doc:`Rate Limiting Architecture & Algorithms <rate_limiting>` — In-depth guide to token buckets,
  sliding windows, and multi-tier perimeter defense.

- :doc:`Redis Architecture & Data Structures <redis>` — In-memory caching, strings, hashes, sorted
  sets, and distributed locks.

- :doc:`Microservices Architecture <microservices>` — Domain boundaries, service meshes, and
  sagas.

- :doc:`Backend and System Design Topics <backend_and_system_design_topics>` — Practice walkthroughs and URL
  shortener case study.

- :doc:`Load Balancing and Reverse Proxies <../networking/load_balancing>` — Layer 4 and Layer 7
  traffic routing.

- :doc:`CDNs and Edge Caching <../networking/cdn>` — Cache hierarchies and edge delivery networks.
