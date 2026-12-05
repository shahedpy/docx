Database
========

.. figure:: assets/database-topic-map.svg
   :alt: A relational table with keys and joins is contrasted with documents, key-value records,
         graphs, and wide-column families. The comparison does not imply that NoSQL lacks
         transactions or that every SQL application has the same scaling needs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose from data relationships and access patterns, then test operational fit.

Overview
--------

A database is an organized place where an application stores data so it can
be created, read, updated, searched, and deleted later.

Databases are essential for storing and managing backend application data.
They keep information structured, reliable, and easy for applications to use.


Example
-------

A social media app stores many kinds of data, such as:

- User profiles
- Posts
- Comments
- Likes
- Messages

All of this data is kept inside a database so the app can show the right
information to the right user when it is needed.


.. legacy-anchor:: why-we-need-databases

Database Benefits
-----------------

Databases help applications:

- Store large amounts of data
- Access data quickly
- Update information easily
- Prevent unnecessary data duplication
- Keep data secure


.. _sql-vs-nosql:

SQL vs NoSQL Paradigms
----------------------

.. figure:: assets/sql-vs-nosql-database-paradigms.svg
   :alt: Animated comparison of relational tables and foreign keys, a transaction that commits or rolls back, and one distributed document-store design. The third panel illustrates partitioning by key; distribution and transaction support depend on the database product and configuration.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relational data, transaction boundaries, and distributed non-relational partitioning across nodes.

Relational (SQL) and non-relational (NoSQL) databases differ fundamentally in their
underlying data models, query interfaces, and scaling paradigms:

* **SQL (Relational Databases)**: Standardizes on fixed schemas, typed columns,
  tables linked via foreign keys, declarative ``JOIN`` operations, and strict ACID
  guarantees. Best suited for structured business entities, complex relational queries,
  and financial ledgers (e.g., PostgreSQL, MySQL).
* **NoSQL (Non-Relational Databases)**: Prioritizes flexible, dynamic schemas,
  horizontal scale-out capabilities, and specialized access patterns optimized for
  massive data volumes and throughput.

The Four NoSQL Architectural Archetypes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: NoSQL Archetypes and Core Characteristics
   :header-rows: 1
   :widths: 20 22 30 28

   * - Archetype
     - Flagship Examples
     - Primary Architectural Fit
     - Optimal Use Cases
   * - **Key-Value Store**
     - Redis, Memcached, AWS DynamoDB
     - Simple hash-table lookup by partition key with sub-millisecond latency.
     - Session management, caching, user shopping carts, token registries.
   * - **Document Database**
     - MongoDB, Couchbase, AWS DocumentDB, Google Cloud Firestore
     - Hierarchical, self-describing semi-structured documents (JSON, BSON).
     - User profiles, e-commerce product catalogs, content management.
   * - **Wide-Column Store**
     - Apache Cassandra, ScyllaDB, HBase
     - Partitioned rows with sparse dynamic columns and a write path built around :ref:`LSM trees <database-lsm-tree>`.
     - High-volume telemetry, time-series metrics, financial tick data, event logs.
   * - **Graph Database**
     - Neo4j, Amazon Neptune, ArangoDB
     - Nodes, directed relationships (edges), and properties; optimized for pointer-hopping traversals.
     - Social follower networks, recommendation engines, fraud detection graphs.

Architectural Myth: "Is NoSQL Never ACID?"
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A widespread misconception is that choosing NoSQL requires sacrificing ACID guarantees:

* **The Reality**: Modern NoSQL systems have evolved beyond pure eventual consistency.
  For example, **MongoDB** introduced multi-document ACID transactions across replica
  sets and sharded clusters in version 4.0+, while **AWS DynamoDB** provides atomic
  multi-table transactions (``TransactWriteItems``).
* **Selection Criterion**: Choose between SQL and NoSQL based on **data access patterns,
  relationship complexity, and query predictability**, rather than outdated assumptions
  that NoSQL cannot guarantee data consistency.

---

.. _distributed-database-guarantees:

Distributed Systems Guarantees: CAP and PACELC Theorems
-------------------------------------------------------

.. figure:: assets/cap-partition-choice.svg
   :alt: Visual diagram showing the trade-off during a network partition between Consistency and Availability under the CAP theorem.
   :align: center
   :width: 100%
   :class: topic-infographic

   During a network partition, a distributed database must explicitly choose between Consistency (PC) and Availability (PA).

The CAP Theorem
~~~~~~~~~~~~~~~

Formulated by Eric Brewer and proved by Gilbert and Lynch, the **CAP Theorem** states
that in any asynchronous network subject to communication failures, a distributed data
store can simultaneously provide at most two of the following three guarantees:

* **Consistency (C)**: Every read receives the most recent write or an error (linearizability).
* **Availability (A)**: Every non-failing node returns a non-error response for every request
  (though the data might be stale).
* **Partition Tolerance (P)**: The system continues to operate despite arbitrary message
  loss or network delays between servers.

.. important::

   **It is NOT "Pick 2 of 3"**: Because physical network hardware, routers, and cross-data-center
   cables will inevitably drop packets or experience network partitions (:math:`P`), **Partition
   Tolerance is non-negotiable in distributed systems**.
   Therefore, the true architectural trade-off is: **When a network partition occurs, does the
   system choose Consistency (CP) or Availability (AP)?**

The PACELC Theorem
~~~~~~~~~~~~~~~~~~

.. figure:: assets/pacelc-theorem-tradeoffs.svg
   :alt: The PACELC theorem extending CAP to account for normal operations, balancing latency versus consistency.
   :align: center
   :width: 100%
   :class: topic-infographic

   PACELC captures the trade-offs during network partitions (Availability vs Consistency) and normal operations (Latency vs Consistency).

Formulated by Daniel Abadi in 2012, the **PACELC Theorem** extends CAP to explain how
distributed databases behave during normal, partition-free operations:

.. code-block:: text

   If [P]artition:
       Choose [A]vailability OR [C]onsistency;
   [E]lse (Normal Operation):
       Choose [L]atency OR [C]onsistency.

* **PA / EL Systems** (e.g., **Apache Cassandra**, **AWS DynamoDB**, **Couchbase**):

  * *During a partition*: Prioritizes Availability (nodes accept writes locally).
  * *During normal operation*: Prioritizes Low Latency via asynchronous replication;
    reads return immediately without waiting for cross-node quorum acknowledgments.
* **PC / EC Systems** (e.g., **Google Spanner**, **CockroachDB**, **HBase**, **PostgreSQL with Synchronous Standby**):

  * *During a partition*: Prioritizes Consistency (rejects or pauses writes until a
    majority consensus quorum confirms state).
  * *During normal operation*: Prioritizes Strong Consistency, accepting higher write
    latency due to synchronous cross-replica roundtrips.

Tunable Consistency in Production
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern distributed systems allow developers to tune consistency per query rather than
locking into a single rigid mode:

* **Apache Cassandra**: Supports granular consistency levels per statement (``ONE``,
  ``QUORUM``, ``ALL``). Enforcing :math:`R + W > N` (where :math:`R` is read quorum,
  :math:`W` is write quorum, and :math:`N` is replication factor) guarantees strong
  consistency without sacrificing system configurability.
* **AWS DynamoDB**: Offers **Eventually Consistent Reads** (default, lowest latency)
  and **Strongly Consistent Reads** (returns the latest committed write at double the
  read capacity unit cost).

Architectural Scenario: Shopping Cart vs. Bank Balance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When choosing between AP/EL and PC/EC architectures:

* **E-Commerce Shopping Cart**: Choose **Availability (AP / EL)**. If an availability-zone
  partition occurs, allow shoppers to continue adding items to their cart. Temporary cart
  divergence can be reconciled later using Conflict-Free Replicated Data Types (CRDTs)
  or union-merges. A dropped cart means lost revenue.
* **Banking Ledger & Double-Entry Balance**: Choose **Consistency (PC / EC)**. During
  a network partition, the system must reject or delay withdrawal requests rather than
  risk allowing double-spending or corrupted monetary balances.

---

.. _database-scaling-strategies:
.. _database-scalability-replication-sharding:

Database Scaling Strategies and Architectural Patterns
------------------------------------------------------

.. figure:: assets/database-scaling-spectrum-overview.svg
   :alt: Architectural overview mapping 10 database scaling techniques across four progressive operational tiers: Engine and Query Optimizations, Single-Node Resource Sizing, Schema and Storage Refactoring, and Distributed Topology Scaling.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database scaling progresses systematically across four operational tiers: engine query tuning, single-node capacity, schema refactoring, and distributed topology.

When application workloads expand, database systems face capacity ceilings across CPU, memory
buffer pools, disk I/O operations per second (IOPS), and network socket limits. Scaling a
database requires diagnosing the specific bottleneck and applying the most cost-effective
technique rather than prematurely adopting complex distributed architectures.

Engineering teams follow an **"Optimize-First" Scaling Hierarchy**:

1. **Tier 1: Engine & Query Optimizations** (*Strategic Indexing*, *Query Optimization*) —
   Eliminates full table scans and redundant execution paths with zero infrastructure cost.
2. **Tier 2: Single-Node Sizing & Multiplexing** (*Vertical Scaling*, *Connection Pooling*) —
   Maximizes compute/RAM efficiency and eliminates thread/process context thrashing on a single instance.
3. **Tier 3: Schema & Storage Refactoring** (*Vertical Partitioning*, *Strategic Denormalization*, *Materialized Views*) —
   Restructures physical storage layouts to maximize buffer cache density and eliminate runtime joins.
4. **Tier 4: Distributed Topology Scaling** (*Application Caching Tier*, *Database Replication*, *Horizontal Sharding*) —
   Distributes read and write load across independent physical nodes and in-memory caches.


Technique 1: Strategic Database Indexing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/database-indexing-scan-vs-btree.svg
   :alt: Visual diagram showing sequential full table scan scanning every disk page versus a B-Tree index traversal pinpointing records in 3 page reads.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database indexes transform linear full table scans into logarithmic tree traversals, balancing read speed against write cost.

Without an index, finding a single row in a table with 100 million records forces the
database engine to inspect every disk page sequentially from beginning to end—a **Full Table Scan**
(:math:`O(N)` disk I/O), consuming minutes of CPU time and saturating disk read queues.

An index is an auxiliary data structure (typically a **B+Tree**) that maintains an ordered
mapping of column values to physical disk tuple locators (heap tuple IDs or clustered primary keys).

Index Types and Production Selection
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **B+Tree Indexes**: The default for relational systems (PostgreSQL, MySQL InnoDB, Oracle).
  Multi-way self-balancing search trees with high fan-out (branching factors of 100–500).
  A B+Tree of height 3 or 4 locates any record among 100 million rows in only **3 to 4 disk page reads**
  (:math:`O(\log N)`), reducing latency from 30,000 ms to under 1 ms.
* **Covering Indexes (Index-Only Scans)**: An index containing all columns requested by a
  query (e.g., ``CREATE INDEX idx_users_email_name ON users(email) INCLUDE (name);``).
  The database satisfies the query entirely from the B+Tree pages in memory, completely bypassing
  the physical table heap.
* **Partial / Filtered Indexes**: Indexes only a subset of rows meeting a predicate (e.g.,
  ``CREATE INDEX idx_active_orders ON orders(user_id) WHERE status = 'pending';``). Saves massive
  disk space and keeps index pages small and memory-resident.
* **Hash Indexes**: :math:`O(1)` point lookups; unsupported for range scans (``>``, ``<``, ``BETWEEN``).

Engineering Trade-offs & Pitfalls
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Write Amplification**: Every ``INSERT``, ``UPDATE``, and ``DELETE`` must synchronously
  traverse and update every index defined on the table, acquiring page locks and causing WAL bloat.
* **Buffer Pool Pollution**: Unused or low-cardinality indexes (e.g., boolean flags) consume
  valuable RAM in the database buffer cache, evicting active data pages.


Technique 2: Vertical Scaling (Scale-Up)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/vertical-vs-horizontal-scaling.svg
   :alt: Animated 3-step comparison of system scaling strategies: Step 1 shows single-server saturation when surge traffic exhausts CPU and memory. Step 2 illustrates vertical scaling (scale-up) where hardware is upgraded to a larger machine, facing physical hardware ceilings and single points of failure. Step 3 demonstrates horizontal scaling (scale-out) where an elastic pool of instances automatically adds capacity when busy and deprovisions machines when quiet.
   :align: center
   :width: 100%
   :class: topic-infographic

   Vertical scaling expands single-node hardware to keep the working set memory-resident; horizontal scaling distributes load across an elastic pool of nodes.

Vertical scaling upgrades the physical or virtual hardware resources of the existing database server:
adding vCPU cores, expanding RAM, upgrading to high-throughput NVMe SSD storage, and increasing
network bandwidth.

.. _database-buffer-pool:

Buffer Pool Sizing Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

PostgreSQL's ``shared_buffers`` and the MySQL ``innodb_buffer_pool_size``
setting govern memory for frequently accessed table and index pages. A
buffer hit lets the executor read a page already in memory while the query
continues to execute. Keeping more of the active working set in memory can
reduce storage reads. The benefit depends on the workload and the memory
available to the rest of the system.

.. figure:: assets/database-cache-boundaries.svg
   :alt: An application-side result hit returns rows before SQL runs. A database
         buffer hit supplies table or index pages while the SQL query runs.
   :align: center
   :width: 100%
   :class: topic-infographic

   A query result hit skips SQL execution. A buffer hit skips reading the page into database memory.

In PostgreSQL, compare executions with ``EXPLAIN (ANALYZE, BUFFERS)`` on a
representative ``SELECT``. A shared ``hit`` means a block was already in
PostgreSQL's buffer cache. A shared ``read`` can still be served from the
operating system's page cache. See the
`PostgreSQL EXPLAIN reference <https://www.postgresql.org/docs/current/sql-explain.html>`__
and `InnoDB buffer pool documentation <https://dev.mysql.com/doc/refman/8.0/en/innodb-buffer-pool.html>`__.

Engineering Trade-offs & Limits
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Hardware Ceilings**: Even the largest cloud instances (e.g., AWS ``u-24tb1.metal`` with 24TB RAM
  and 448 vCPUs) have an absolute physical limit.
* **Non-Linear Cost Curve**: Cloud providers price high-end memory-optimized instances with steep
  exponential premiums compared to multiple standard nodes.
* **Single Point of Failure (SPOF)**: A single vertically scaled instance requires scheduled downtime
  for instance resizing and remains vulnerable to hardware failures without standby replication.


Technique 3: Application Caching Tier
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An :ref:`application cache <caching-application-cache>` can offload repeated
reads from the database.

.. legacy-anchor:: caching-patterns-in-production

.. legacy-anchor:: production-failure-scenarios-mitigations

See :ref:`caching-read-write-policies` for population and write strategies
and :ref:`caching-failure-modes` for stampedes and repeated lookups for
absent data.

.. _database-query-result-caching:

Query Result Caching
^^^^^^^^^^^^^^^^^^^^

A query result cache stores returned rows or aggregates in the application
tier, for example in Redis or Memcached. An eligible hit can skip the entire
SQL execution. Good candidates include country lists, frequently requested
catalog records, and reports that can tolerate a freshness window.

For a report, build the key from a stable query identifier, the bound
parameters, and any tenant or permission scope that changes the result.
Invalidate the entry after committed changes to its source data or use a TTL
that matches the acceptable staleness. Reads that require transactional
freshness should use the database directly. Verify an eligible repeat read
by checking both the result-cache hit and the absence of a corresponding SQL
call in the trace.

For reports that need to be queried directly in SQL, see the section on
:ref:`materialized views <database-materialized-views>`.


.. _database-replication-read-scaling:

Technique 4: Database Replication and Read Scaling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/replication-vs-sharding.svg
   :alt: Comparison of primary-replica database replication for read scaling versus horizontal sharding for write and storage scaling.
   :align: center
   :width: 100%
   :class: topic-infographic

   Replication duplicates identical data across nodes to scale reads and provide failover; sharding partitions disjoint datasets across machines to scale writes and storage.

Database replication maintains synchronized copies of the complete dataset across multiple physical nodes.
In a **Primary-Replica (Master-Slave)** topology:

* All write operations (``INSERT``, ``UPDATE``, ``DELETE``, DDL) are executed on the **Primary** instance.
* The primary writes changes to its Write-Ahead Log (WAL) or binary log and streams them across the network
  to one or more **Read Replicas**.
* Application read traffic is load-balanced across the replicas, enabling horizontal scale-out of read throughput.

Synchronous vs. Asynchronous Replication
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Synchronous Replication**:
   The primary commits locally, transmits WAL records to standby replicas, and waits for acknowledgment
   from at least one replica before returning success to the client.

   - *Advantage*: Zero data loss guarantee (Recovery Point Objective :math:`\text{RPO} = 0`); any synchronous
     standby can be promoted instantly during failover.
   - *Drawback*: Slower write throughput; transaction latency is bound to network roundtrip times of the slowest replica.

2. **Asynchronous Replication**:
   The primary commits locally and acknowledges the client immediately, streaming log updates to replicas in the background.

   - *Advantage*: Fast write response times; replica network partitions do not block incoming client writes.
   - *Drawback*: Introduces **Replication Lag**; if the primary crashes unrecoverably, transactions not yet streamed
     to replicas are lost (:math:`\text{RPO} > 0`).

Production Failure Analysis: Replication Lag & "Read-Your-Own-Writes"
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **The Problem Scenario**: A user navigates to their profile page, changes their avatar and display name,
  clicks "Save", and is redirected back to their profile. To their frustration, the reloaded page displays
  their old avatar!
* **The Root Cause**: The application executed the ``UPDATE`` write on the **Primary** database. However, the subsequent
  profile render routed its ``SELECT`` query to a **Read Replica** that was experiencing a 600 ms replication lag.
* **The Architectural Fix ("Read-Your-Own-Writes")**:

  - Route all read queries originating from the modifying user session to the **Primary database** for a
    short cooldown window (e.g., 5 seconds) after any update.
  - Alternatively, track the transaction commit Log Sequence Number (LSN) in the user's session token;
    route reads to replicas only if ``replica_lsn >= session_lsn``, falling back to the primary if the replica lags.


.. _database-table-partitioning:

Horizontal Table Partitioning (Single-Server)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before distributing tables across separate physical database servers, databases can
split a single huge table into smaller, manageable physical **partitions** on the
same database server (for example, PostgreSQL declarative partitioning by date range,
list, or hash):

.. code-block:: sql

   CREATE TABLE orders (
       order_id BIGINT NOT NULL,
       created_at DATE NOT NULL,
       total_cents INT NOT NULL
   ) PARTITION BY RANGE (created_at);

   CREATE TABLE orders_2025 PARTITION OF orders
       FOR VALUES FROM ('2025-01-01') TO ('2026-01-01');
   CREATE TABLE orders_2026 PARTITION OF orders
       FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');

* **Partition Pruning**: Queries filtering on the partition key (e.g.,
  ``WHERE created_at >= '2026-01-01'``) automatically scan only the matching partition
  instead of the entire multi-year table.
* **Operational Maintenance**: Archiving or purging old records becomes an instant
  metadata operation (``DROP TABLE orders_2024``) rather than an expensive multi-million-row
  ``DELETE`` that fragments B-Trees and causes vacuum bloat.

.. list-table:: Replication vs. Table Partitioning vs. Sharding
   :header-rows: 1
   :widths: 18 28 28 26

   * - Strategy
     - What It Does
     - Primary Bottleneck Solved
     - Key Trade-off
   * - **Replication**
     - Copies the complete dataset to read replicas.
     - Read throughput and high availability (failover).
     - Replication lag can serve slightly stale reads.
   * - **Partitioning**
     - Splits one large table into smaller parts on one server (e.g., by year or region).
     - Giant table scan latency and index/archival bloat.
     - Still constrained by a single server's CPU, RAM, and write IOPS.
   * - **Sharding**
     - Distributes disjoint subsets of rows across multiple independent DB servers.
     - Massive storage volume and write throughput beyond one machine.
     - Cross-shard joins, distributed transactions, and hot-shard keys.


.. _database-horizontal-sharding:

Technique 5: Horizontal Sharding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/horizontal-sharding-routing.svg
   :alt: A logical Customers table split by the country shard key into Shard 1 (Japan rows) on Node A and Shard 2 (UK rows) on Node B, with a shard router forwarding a Japan query directly to Node A.
   :align: center
   :width: 100%
   :class: topic-infographic

   Horizontal sharding splits one logical database into disjoint shards across independent physical nodes, routing queries by shard key.

A single database server can only hold so much data and handle so many concurrent writes.
As an application grows, vertical scaling (buying more CPU, RAM, and faster NVMe storage)
eventually hits physical hardware ceilings and steep cost curves. **Horizontal Sharding**
bypasses this single-machine limit by splitting one logical database into smaller, disjoint
subsets of rows called **shards**. Each shard lives on a separate database server (**node**)
with its own dedicated CPU, RAM, and disk, and together the nodes act as one logical database.

How Data Is Split: Shard Keys and Routing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To distribute rows across nodes, you choose a **shard key**—a column (or set of columns)
whose value determines which shard owns each record.

Consider a ``Customers`` table with columns ``(id, name, country)``:

.. list-table:: Splitting a Customers table by ``country`` shard key
   :header-rows: 1
   :widths: 15 25 25 35

   * - ``id``
     - ``name``
     - ``country`` (Shard Key)
     - Target Shard & Node
   * - ``001``
     - Sasuke
     - ``Japan``
     - **Shard 1** (Node A)
   * - ``002``
     - Alisa
     - ``Japan``
     - **Shard 1** (Node A)
   * - ``003``
     - Jonathan
     - ``UK``
     - **Shard 2** (Node B)

When a client runs a query that includes the shard key (for example,
``SELECT * FROM customers WHERE country = 'Japan'``), a **shard router / coordinator**
inspects the key, resolves ``Japan -> Shard 1``, and forwards the query directly to Node A
without touching Node B.

.. note::

   **Choosing a Shard Key**: While ``country`` makes row grouping easy to visualize,
   low-cardinality attributes can create **hot shards** if most traffic comes from one
   region. In production, choose a high-cardinality key aligned with your dominant query
   pattern (such as ``tenant_id`` or ``user_id``) so load spreads evenly across nodes.

Partitioning Strategies
^^^^^^^^^^^^^^^^^^^^^^^

* **Range-Based Sharding**: Assigns records to shards based on contiguous key ranges (e.g., Users 1–1,000,000
  to Shard 1, 1,000,001–2,000,000 to Shard 2). Enables efficient range scans, but monotonically increasing keys
  concentrate all write activity on the latest shard (the "Hot Shard" problem).
* **Hash-Based Sharding**: Applies a cryptographic hash function to the partition key (e.g., ``hash(user_id) % N``).
  Spreads writes uniformly across nodes but breaks range scan efficiency.
* **Consistent Hashing**: Maps shards and keys to a 360-degree circular hash ring. When adding or removing
  nodes, only :math:`\approx 1/N` of keys are migrated across the network, preventing catastrophic cluster-wide
  rebalancing storms.

When to Shard vs. When Not to Shard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Sharding removes single-machine resource constraints, allowing storage and write throughput to
scale horizontally. However, distributing data across many independent servers makes the system
significantly harder to operate. Following the **"Optimize-First" Scaling Hierarchy**, adopt
sharding only when query tuning, indexing, connection pooling, caching, read replicas, and
vertical scaling can no longer keep up with storage volume or write load.

Operational Challenges of Sharding
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Cross-Shard Joins**: Joining tables that reside on different physical shard servers requires distributed
  scatter-gather network queries, destroying query latency. Tables must be co-located by shard key.
* **Distributed Transactions**: Atomic transactions spanning multiple shards require Two-Phase Commit (2PC)
  protocols or asynchronous **Saga Patterns**, introducing severe latency and blocking risks.
* **Schema Migrations**: Executing DDL changes across hundreds of independent physical shards requires
  specialized orchestration frameworks and blue/green rollout automation.


Technique 6: Query Optimization & Plan Tuning
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/database-query-optimization-and-materialized-views.svg
   :alt: Visual architecture illustrating the Cost-Based Optimizer selecting efficient physical execution plans alongside Materialized Views persisting precomputed analytical aggregations to disk for sub-millisecond retrieval.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Cost-Based Optimizer evaluates physical access paths to minimize disk I/O; materialized views eliminate recurring compute by storing precalculated rollups on disk.

SQL is a declarative language: you specify *what* data to retrieve, not *how* to retrieve it.
The database engine's **Cost-Based Optimizer (CBO)** analyzes table cardinality statistics, histograms,
and index distributions to formulate candidate execution trees and select the lowest estimated cost plan.

Execution Plan Analysis with ``EXPLAIN (ANALYZE, BUFFERS)``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To tune slow queries, inspect actual physical operations using ``EXPLAIN (ANALYZE, BUFFERS)``:

.. code-block:: sql

   EXPLAIN (ANALYZE, BUFFERS)
   SELECT order_id, total_amount
   FROM orders
   WHERE customer_id = 1042 AND status = 'completed';

Look for three critical red flags:

1. **Seq Scan on Large Tables**: Indicates missing indexes or un-SARGable WHERE clauses.
2. **High Shared Hit / Read Buffer Counts**: Indicates the query is reading thousands of memory pages
   to return a handful of rows.
3. **External Sort / Disk Spills**: The ``work_mem`` allocation was too small, forcing the database
   to spill sort or hash operations to temporary disk files.

Core Query Optimization Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Ensure SARGability (Search Argument Able)**: Functions applied to indexed columns in WHERE clauses
  (e.g., ``WHERE DATE(created_at) = '2026-01-01'``) prevent index range scans, forcing a full table scan.
  Rewrite using range bounds: ``WHERE created_at >= '2026-01-01' AND created_at < '2026-01-02'``.
* **Eliminate ``SELECT *``**: Fetching unneeded wide columns or JSON blobs bloats network serialization
  and prevents the optimizer from executing fast index-only scans.
* **Avoid ORM N+1 Query Traps**: Fetching child records in an application loop generates :math:`N+1` individual
  network roundtrips. Use ``JOIN FETCH``, prefetching, or batch queries (``WHERE id IN (...)``).


Technique 7: Database Connection Pooling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/database-connection-pooling-architecture.svg
   :alt: Comparison between unpooled client connections causing OS process memory exhaustion and connection pooler multiplexing maintaining bounded server worker processes.
   :align: center
   :width: 100%
   :class: topic-infographic

   Connection poolers multiplex thousands of ephemeral client connections across a bounded, optimal pool of backend database worker processes.

In systems like PostgreSQL, each client connection spawns a dedicated operating system process
consuming **8MB to 10MB of RAM** plus connection state buffers. Opening hundreds or thousands of
direct connections from distributed microservices leads to severe memory exhaustion, OS context-switching
thrashing, and connection refusal crashes (``FATAL: sorry, too many clients already``).

A connection pooler (e.g., **PgBouncer**, **HikariCP**, **ProxySQL**) sits between applications and
the database, maintaining an active, warmed pool of database connections and multiplexing client queries.

Connection Pooling Modes
^^^^^^^^^^^^^^^^^^^^^^^^

* **Session Pooling**: A client is assigned a server connection for its entire connection lifetime.
  Offers full compatibility with prepared statements and session variables, but limits concurrency
  to the pool size.
* **Transaction Pooling**: The pooler assigns a physical database connection to a client only for the
  duration of an active transaction. Once committed or rolled back, the connection is instantly returned
  to the pool for another client. Allows 100 backend database processes to seamlessly serve **10,000+ active application clients**!
* **Statement Pooling**: Connections are rotated per SQL statement (breaks multi-statement transactions;
  rarely used in OLTP).

The Optimal Connection Pool Sizing Formula
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A common misconception is that increasing connection pool size improves throughput. In reality, once
connections exceed the hardware's physical concurrency capacity, threads compete for CPU and disk cache,
and throughput collapses.

PostgreSQL core developers and HikariCP benchmarks establish the empirical sizing formula:

.. math::

   \text{Connections} = (\text{CPU Cores} \times 2) + \text{Effective Spindle Count}

On a server with 16 vCPUs and high-speed NVMe storage, a pool of **32 to 40 connections** routinely delivers
higher throughput and lower tail latency than an unconstrained pool of 1,000 connections!


Technique 8: Vertical Partitioning (Column Splitting)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/database-vertical-partitioning-and-denormalization.svg
   :alt: Architectural comparison of vertical partitioning splitting wide tables to increase buffer pool page density versus strategic denormalization pre-joining tables into redundant read models to eliminate JOIN latency.
   :align: center
   :width: 100%
   :class: topic-infographic

   Vertical partitioning maximizes memory buffer pool density by isolating hot narrow columns from cold wide BLOBs; denormalization eliminates multi-table join latency.

Relational databases store tables in fixed-size physical pages (8KB in PostgreSQL, 16KB in MySQL InnoDB).
When a table contains wide, infrequently accessed columns (e.g., text descriptions, user bio, JSON payloads,
or avatar BLOBs), each 8KB disk page holds only a tiny number of rows.

**Vertical Partitioning** splits a wide table into two or more narrower tables sharing the same primary key:

* **Hot Core Table** (e.g., ``Users_Core``): Contains frequently filtered, queried, and joined columns
  (``user_id``, ``email``, ``name``, ``status``). Row size: 80 bytes.
* **Cold Extension Table** (e.g., ``Users_Profile``): Contains bulky, rarely accessed attributes
  (``user_id``, ``bio``, ``address``, ``profile_pic_blob``). Row size: 2,500 bytes.

Buffer Pool Cache Density Multiplier
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* *Before Splitting*: An 8KB page fits only :math:`\approx 3` rows of the monolithic table. Querying a list of
  active users reads hundreds of thousands of pages, 96% of which contains unneeded bio and photo data.
* *After Splitting*: An 8KB page fits **100 rows** of ``Users_Core``. The database buffer pool holds **33x more users in memory**,
  increasing cache hit ratios from 20% to 98% and accelerating table scans by orders of magnitude.


Technique 9: Strategic Denormalization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Relational normalization (Third Normal Form / 3NF) eliminates redundancy and prevents update anomalies.
However, in high-throughput read-heavy systems, reconstructing entities requires multi-table relational
``JOIN`` operations (Nested Loops, Hash Joins, Merge Joins) that consume massive CPU and memory work buffers.

**Strategic Denormalization** deliberately duplicates specific columns across related tables to create
optimized **Read Models** that satisfy critical read access patterns in a single index lookup without joins.

Implementation Example: Pre-Joined Read Model
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Consider an e-commerce order history dashboard:

* *Normalized (3NF)*: Querying orders requires joining ``Orders``, ``Customers``, and ``Order_Items``
  and ``Products``. Under 5,000 requests per second, join processing exhausts database CPU.
* *Denormalized Read Model*: Store a consolidated table ``Customer_Orders`` embedding ``customer_name``,
  ``product_name``, ``unit_price``, and ``order_status``.
* *Read Latency*: Querying order details drops from a 12 ms multi-table join to a **0.4 ms single-table index lookup**.

Managing Denormalization Trade-offs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Write Amplification**: Updating an attribute (e.g., changing a product's title) requires modifying
  both the canonical product table and every denormalized record.
* **Synchronization Mechanisms**: To prevent data drift, update denormalized models using asynchronous
  **Change Data Capture (CDC)** (e.g., Debezium streaming WAL changes to Kafka) or the **Transactional Outbox Pattern**.


.. _database-materialized-views:

Technique 10: Materialized Views & Analytical Rollups
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A standard SQL View is merely a stored query alias: every time an application queries the view, the database
re-executes the underlying SQL join and aggregation from scratch.

A **Materialized View** executes the query and **physically writes the computed result to disk as a concrete table**,
complete with its own dedicated B-Tree indexes. Subsequent queries read the precalculated table with sub-millisecond latency.

Use Cases and Refresh Mechanics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Analytical Dashboards & Financial Rollups**: Calculating monthly merchant revenue (``SUM(amount)``, ``COUNT(*)``)
  across 50 million transaction rows takes 15 seconds on a base table. Precomputing this into a materialized view
  allows merchant dashboards to load in **1 ms**.
* **Non-Blocking Refresh**: Standard ``REFRESH MATERIALIZED VIEW`` acquires an exclusive table lock, blocking
  incoming read queries. Modern production databases support:

  .. code-block:: sql

     REFRESH MATERIALIZED VIEW CONCURRENTLY monthly_merchant_sales;

  This refreshes data in the background without acquiring exclusive read locks, keeping public APIs responsive.


Decision Framework: Selecting and Sequencing Database Scaling Paths
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Database Scaling Techniques: Architectural Comparison Matrix
   :header-rows: 1
   :widths: 20 18 16 22 24

   * - Scaling Technique
     - Primary Bottleneck Solved
     - Infrastructure Cost
     - Engineering Complexity
     - Optimal Use Case
   * - **1. Strategic Indexing**
     - Disk I/O & Table Scans
     - Zero
     - Low
     - Any query with selective WHERE predicates or ordering.
   * - **2. Vertical Scaling**
     - CPU, RAM & Buffer Pool
     - Moderate to High
     - Lowest
     - Monolithic workloads before reaching cloud hardware ceilings.
   * - **3. Application Caching**
     - Read Throughput & DB Latency
     - Moderate
     - Moderate
     - Read-heavy data with high repetition and tolerance for TTL staleness.
   * - **4. Horizontal Sharding**
     - Storage Volume & Write Throughput
     - Very High
     - Highest
     - Massive multi-terabyte datasets exceeding single-node write capacity.
   * - **5. Database Replication**
     - Read Scale & High Availability
     - Moderate
     - Low to Moderate
     - High read-to-write ratio systems requiring automatic failover.
   * - **6. Query Optimization**
     - CPU Spikes & Disk Temp Spills
     - Zero
     - Low to Moderate
     - Eliminating N+1 queries, un-SARGable clauses, and bad join plans.
   * - **7. Connection Pooling**
     - RAM Overhead & Thread Thrashing
     - Low
     - Low
     - Concurrency spikes and thousands of microservice clients.
   * - **8. Vertical Partitioning**
     - Buffer Pool Eviction & Page Density
     - Zero
     - Moderate
     - Tables with wide, rarely accessed BLOBs or text attributes.
   * - **9. Denormalization**
     - Multi-Table JOIN Latency
     - Low
     - Moderate to High
     - Read-heavy OLTP APIs requiring sub-millisecond point queries.
   * - **10. Materialized Views**
     - Analytical Aggregation Compute
     - Low (Disk Storage)
     - Low to Moderate
     - Daily/monthly reporting dashboards and complex metric summaries.

---

Real-Life Analogy
-----------------

Think about spreadsheets and databases like this:

- Excel sheet: useful for small data
- Database: useful for millions of rows of data

A database can efficiently handle huge amounts of information that would be
difficult to manage in spreadsheets.


Selection Guidelines
--------------------

- Use relational databases when data relationships and transactions are critical.
- Compare relational and NoSQL options against actual access patterns; neither
  flexible schemas nor horizontal scaling automatically requires NoSQL.

Before selecting a database, identify the operations the application performs
most often and the guarantees each one needs. Compare:

* Data shape, relationships, constraints, and expected schema changes.
* Query patterns, including joins, range scans, and key-based lookups.
* Read-to-write ratio, request volume, data growth, and latency targets.
* Transaction boundaries, consistency needs, and acceptable staleness.
* Backup, restore, availability, operational skills, and total cost.

Use a representative workload to validate the choice. A data model that makes
common operations straightforward can be more useful than selecting a database
from a technology category alone.

Advanced Database Concepts
--------------------------

1. **MVCC (Multi-Version Concurrency Control)** - Enables non-blocking reads by
   serving snapshot versions of data. For full architecture, see
   :doc:`Transactions and Concurrency Control <../sql/transactions_and_concurrency>`.
2. **Write-Ahead Log (WAL)** - Logs changes before applying them to ensure durability and crash recovery.
3. **Deadlocks** - Circular waits between transactions; database engines detect them
   via Wait-For Graphs and abort a victim transaction so work can continue.
4. **Phantom Reads** - A concurrency anomaly where new rows appear in re-run queries during a transaction.
5. **Isolation Levels** - Define how transactions interact and prevent anomalies (Read Uncommitted → Serializable).
6. **Query Planner** - Decides how to execute a SQL query (for index lookup
   trade-offs and examples, see :ref:`sql-indexes`).
7. **Execution Plan** - A step-by-step breakdown of how the database will run your query.
8. **Index-only Scan** - Reads requested columns from an index; visibility rules
   may still require table access, depending on the database.
9. **Covering Index** - An index that includes all the columns needed for a query.
10. **Partial Indexes** - Indexes only a subset of rows that meet a condition (e.g., active = true).
11. **Materialized Views** - Precomputed query results stored like a table and refreshed periodically.
12. **Hot Keys** - Frequently accessed values that can create performance bottlenecks in sharded systems.
13. **Query Hints** - Manual directives to influence how a query is executed (e.g., force index usage).
14. **Connection Pooling** - Reuses DB connections to avoid overhead of reconnecting for every query.
15. **Prepared Statements** - Reusable SQL statements; binding values separately
    from SQL syntax helps prevent injection. Preparation alone is not sufficient.

16. **Bitmap Indexes** - Efficient for low-cardinality columns (e.g., gender, boolean flags).
17. :ref:`Bloom Filters <dsa-bloom-filter>` can rule out files during point lookups.
18. :ref:`LSM Trees <database-lsm-tree>` organize writes into sorted runs and merge them in the background.
19. **Time-Series Databases** - Databases optimized for storing and querying time-stamped data.
20. **Vectorized Execution** - Processes batches of rows at once for better CPU cache performance.
21. **Checkpoints** - Recovery positions established by flushing required changes
    to storage; they reduce recovery work and are not database backups.

22. **Vacuuming** - Reclaims space from deleted/updated rows in databases like PostgreSQL.
23. **Foreign Data Wrappers (FDW)** - Lets you query external data sources like APIs or flat files as if they were tables.
24. **Lock Granularity** - The scope at which locks are applied (row-level, table-level, page-level).
25. **Data Skew** - Uneven distribution of data across partitions, leading to performance issues.

.. _database-lsm-tree:

Log-Structured Merge Tree (LSM Tree)
------------------------------------

An LSM tree buffers changes in memory and writes them out as immutable sorted
files. This groups many small writes into sequential disk I/O. Storage
engines such as RocksDB use this design for workloads with sustained writes
and ordered key access.

.. figure:: assets/lsm-tree-write-and-compaction.svg
   :alt: A write is recorded in the write-ahead log and added to a memtable. Flushing creates a sorted SSTable. Compaction merges SSTables into new sorted files in the background.
   :align: center
   :width: 100%
   :class: topic-infographic

   A write enters the WAL and memtable. Flush and compaction build sorted files on disk.

1. **Write.** With a write-ahead log (WAL) enabled, record the change in the
   WAL and apply it to an ordered in-memory table (memtable). Whether an
   acknowledged write survives power loss depends on the WAL sync policy.
2. **Flush.** When the memtable reaches its threshold, freeze it and start a
   new mutable one. Flush the frozen data to disk as a sorted string table
   (SSTable). The WAL supports recovery for writes that were still in memory.
3. **Compact.** Merge selected sorted files into new ones. Compaction can
   discard superseded versions and deletion markers (tombstones) once they
   are no longer needed by snapshots or to hide older values.

Point reads consult memory and candidate sorted files, resolving updates
and deletions by sequence number and snapshot visibility. File indexes and
:ref:`Bloom filters <dsa-bloom-filter>` can avoid unnecessary reads for point
lookups. Range scans may need to merge results across multiple sorted runs.

Compare an LSM engine with a :ref:`B-tree index <dsa-case-study-btree>` on
representative workloads. Measure read amplification (extra reads per query),
write amplification (storage bytes written per logical byte), and space
amplification (stored bytes relative to live data). Include sustained writes
with compaction active. Growing compaction backlog and write stalls can raise
tail latency even if short write bursts perform well.

See the `RocksDB overview <https://github.com/facebook/rocksdb/wiki/RocksDB-Overview>`_
and `write stall documentation <https://github.com/facebook/rocksdb/wiki/Write-Stalls>`_.
