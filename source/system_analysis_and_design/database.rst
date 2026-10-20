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


Why We Need Databases
---------------------

Databases help applications:

- Store large amounts of data
- Access data quickly
- Update information easily
- Prevent unnecessary data duplication
- Keep data secure


Common Database Types
---------------------

Relational Databases (SQL)
~~~~~~~~~~~~~~~~~~~~~~~~~~

Relational databases store data in tables with rows and columns. They are a
good fit when data has clear relationships and the application needs reliable
transactions.

Examples:

- MySQL
- PostgreSQL
- SQLite

NoSQL Databases
~~~~~~~~~~~~~~~

NoSQL databases use more flexible data structures, such as documents,
key-value pairs, wide columns, or graphs. They are often used when the data
shape changes often or the system needs high scalability.

Examples:

- MongoDB
- Redis
- Cassandra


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

Advanced Database Concepts
--------------------------

1. **MVCC (Multi-Version Concurrency Control)** - Enables non-blocking reads by serving snapshot versions of data.
2. **Write-Ahead Log (WAL)** - Logs changes before applying them to ensure durability and crash recovery.
3. **Deadlocks** - Circular waits between transactions; database engines commonly
   detect them and abort a transaction so work can continue.
4. **Phantom Reads** - A type of anomaly where new rows appear in re-run queries during a transaction.
5. **Isolation Levels** - Define how transactions interact (Read Uncommitted → Serializable).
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
