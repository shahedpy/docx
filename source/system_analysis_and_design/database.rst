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
     - MongoDB, Couchbase, AWS DocumentDB
     - Hierarchical, self-describing semi-structured documents (JSON, BSON).
     - User profiles, e-commerce product catalogs, content management.
   * - **Wide-Column Store**
     - Apache Cassandra, ScyllaDB, HBase
     - Partitioned rows with sparse dynamic columns; write-path optimized via LSM-trees.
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

.. _database-scalability-replication-sharding:

Database Scalability: Replication and Horizontal Sharding
---------------------------------------------------------

.. figure:: assets/replication-vs-sharding.svg
   :alt: Comparison of primary-replica database replication for read scaling versus horizontal sharding for write and storage scaling.
   :align: center
   :width: 100%
   :class: topic-infographic

   Replication duplicates identical data across nodes to scale reads and provide failover; sharding partitions disjoint datasets across machines to scale writes and storage.

When database workloads exceed the capacity of a single physical server (CPU, RAM,
or disk I/O limits), database architects apply replication, in-database partitioning,
and horizontal sharding.

Replication: Read Scaling and High Availability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Replication maintains identical copies of the database across multiple physical nodes:

1. **Synchronous Replication**:

   * The primary node flushes the change to WAL and waits for at least one secondary replica
     to write the record before returning success to the client.
   * **Advantage**: Zero data loss (RPO = 0); secondary can fail over immediately.
   * **Drawback**: Slower write throughput; write latency equals the roundtrip time of
     the slowest synchronous replica.
2. **Asynchronous Replication**:

   * The primary acknowledges the write immediately after committing locally, streaming
     WAL updates to replicas in the background.
   * **Advantage**: Fast write response times; replica network delays do not block clients.
   * **Drawback**: Introduces **Replication Lag**; if the primary crashes unexpectedly,
     unreplicated transactions are lost (RPO > 0).

In-Database Partitioning vs. Horizontal Sharding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

It is vital to distinguish between single-instance table partitioning and horizontal sharding:

* **In-Database Partitioning**: A single database engine splits a large table into smaller
  internal physical files (partitions) based on a range, list, or hash key (e.g., partitioning
  an ``audit_logs`` table by month). All partitions reside on the same server instance.
  Accelerates queries via **partition pruning**.
* **Horizontal Sharding**: The dataset is split across **multiple independent database
  servers (shards)**, each possessing its own independent CPU, RAM, and disk storage.
  Enables horizontal scaling of both storage volume and write throughput.

Consistent Hashing
~~~~~~~~~~~~~~~~~~

In sharded environments, routing keys to nodes using naive modulo hashing (``shard = hash(key) % N``)
is disastrous when scaling: adding or removing a single node changes the denominator :math:`N`,
forcing nearly 100% of all keys to be relocated across the network.

To prevent this, distributed databases implement **Consistent Hashing**:

* Keys and servers are mapped to a circular 360-degree hash ring (0 to :math:`2^{32}-1`).
* A key is stored on the first server encountered clockwise along the ring.
* **Advantage**: When adding or removing a server node, **only :math:`\approx 1/N` of the keys
  need to be relocated**, preventing cluster-wide rebalancing storms.

Operational Challenges of Sharding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

While sharding solves extreme scale, it introduces substantial operational complexity:

* **Cross-Shard Joins**: Joining tables that reside on different physical shard servers
  requires distributed scatter-gather queries, incurring severe network latency.
* **Hot Shards**: Uneven hash key distributions or celebrity entities (e.g., an influencer
  with 50 million followers) can overwhelm an individual shard while other nodes remain idle.
* **Schema Migrations**: Running DDL changes across hundreds of independent shards requires
  coordination frameworks and blue/green rollout automation.

Production Failure Analysis: Replication Lag & "Read-Your-Writes" Consistency
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **The Problem Scenario**: A user navigates to their profile page, changes their avatar
  and display name, clicks "Save", and is redirected back to their profile. To their
  confusion, the page still displays their old avatar!
* **The Root Cause**: The application routed the ``UPDATE`` write to the **Primary** database,
  which committed successfully. However, the subsequent page render query routed its
  ``SELECT`` to an asynchronous **Read Replica** that was experiencing a 600ms replication lag.
* **The Architectural Fix ("Read-Your-Own-Writes")**:

  - Route all read queries from the modifying user session to the **Primary database**
    for a short cooldown period (e.g., 5 seconds) after an update.
  - Alternatively, record the transaction's commit Log Sequence Number (LSN) in the
    user's session token; route reads to replicas only if ``replica_lsn >= session_lsn``.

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
17. **Bloom Filters** - Probabilistic data structures used to check if an item might exist (e.g., in Cassandra).
18. **LSM Trees** - Log-structured merge trees optimized for write-heavy workloads (e.g., RocksDB, Cassandra).
19. **Time-Series Databases** - Databases optimized for storing and querying time-stamped data.
20. **Vectorized Execution** - Processes batches of rows at once for better CPU cache performance.
21. **Checkpoints** - Recovery positions established by flushing required changes
    to storage; they reduce recovery work and are not database backups.

22. **Vacuuming** - Reclaims space from deleted/updated rows in databases like PostgreSQL.
23. **Foreign Data Wrappers (FDW)** - Lets you query external data sources like APIs or flat files as if they were tables.
24. **Lock Granularity** - The scope at which locks are applied (row-level, table-level, page-level).
25. **Data Skew** - Uneven distribution of data across partitions, leading to performance issues.
