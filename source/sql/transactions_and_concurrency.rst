.. _sql-transactions-and-concurrency:

=============================================
Transactions, ACID, and Concurrency Control
=============================================

.. figure:: assets/sql-transaction-lifecycle-and-bank-transfer.svg
   :alt: Visual diagram showing the database transaction lifecycle state machine alongside an atomic bank transfer between Alice and Bob.
   :align: center
   :width: 100%
   :class: topic-infographic

   A transaction acts as an atomic logical unit of work: multiple SQL statements either all commit permanently or roll back completely on failure.

Overview
--------

A **database transaction** is a sequence of one or more SQL operations treated as
a single, indivisible logical unit of work. Transactions ensure that a relational
database remains reliable, predictable, and structurally consistent even when
multiple clients execute conflicting operations simultaneously or when hardware,
network connections, or database processes fail midway through an operation.

Without transactional boundaries, multi-step business operations—such as
transferring money between bank accounts, processing e-commerce checkout
orders, reserving airline seats, or allocating warehouse inventory—risk leaving
the database in a partially updated, corrupted state.

This guide covers:

* The transaction lifecycle and core SQL commands (``BEGIN``, ``COMMIT``, ``ROLLBACK``, and ``SAVEPOINT``).
* The four **ACID** reliability guarantees (Atomicity, Consistency, Isolation, and Durability).
* The four classic **concurrency anomalies** (Lost Updates, Dirty Reads, Non-Repeatable Reads, and Phantom Reads).
* Locking protocols, lock modes, and **Two-Phase Locking (2PL)**.
* Concurrency control strategies: **Pessimistic**, **Optimistic (OCC)**, and **Multi-Version Concurrency Control (MVCC)**.
* ANSI SQL-92 **isolation levels** and performance trade-offs in modern database engines.
* Production engineering best practices, two-session verification scripts, and troubleshooting patterns.

---

.. _sql-transaction-lifecycle:

Transaction Lifecycle and Fundamentals
--------------------------------------

A transaction encapsulates business logic spanning multiple rows, tables, or
constraints into a cohesive boundary:

1. **Active State**: The transaction begins. SQL statements (``SELECT``, ``INSERT``, ``UPDATE``, ``DELETE``) execute sequentially.
2. **Partially Committed State**: The final operation completes successfully in memory buffers; changes are logged to the transaction log.
3. **Committed State**: The transaction issues ``COMMIT``. The database flushes the transaction commit record to persistent non-volatile storage (Write-Ahead Log). The changes are now permanent.
4. **Failed / Aborted State**: If an error occurs (such as a foreign key violation, zero balance check, network disconnect, or explicit ``ROLLBACK``), all uncommitted modifications are discarded, restoring the database to its pre-transaction state.

The Bank Transfer Problem
~~~~~~~~~~~~~~~~~~~~~~~~~

Consider a classic financial transfer: Alice (Account A) transfers \$100 to Bob (Account B).

.. code-block:: sql

   -- 1. Begin atomic transaction
   START TRANSACTION;

   -- 2. Verify and debit Alice's account
   UPDATE accounts
   SET balance = balance - 100.00
   WHERE id = 'Alice' AND balance >= 100.00;

   -- 3. Credit Bob's account
   UPDATE accounts
   SET balance = balance + 100.00
   WHERE id = 'Bob';

   -- 4. Make all modifications permanent
   COMMIT;

If the server loses power or encounters an unexpected constraint failure after Step 2
but before Step 3, an atomic transaction guarantees that Alice's account is
**not** debited \$100 in isolation. Upon recovery, the engine inspects its transaction
log, identifies the incomplete transaction, and automatically rolls it back.

Essential Transaction SQL Commands
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Command
     - Purpose
     - Typical Engine Syntax
   * - ``BEGIN`` / ``START TRANSACTION``
     - Explicitly opens a new multi-statement transaction boundary.
     - MySQL: ``START TRANSACTION;`` | PostgreSQL: ``BEGIN;``
   * - ``COMMIT``
     - Saves all transaction modifications permanently to disk storage.
     - ``COMMIT;`` or ``COMMIT WORK;``
   * - ``ROLLBACK``
     - Cancels the transaction and undoes all modifications since ``BEGIN``.
     - ``ROLLBACK;``
   * - ``SAVEPOINT <name>``
     - Establishes a checkpoint within the current transaction for partial rollbacks.
     - ``SAVEPOINT sp1;``
   * - ``ROLLBACK TO <name>``
     - Undoes operations executed after the savepoint without aborting the entire transaction.
     - ``ROLLBACK TO SAVEPOINT sp1;``
   * - ``RELEASE SAVEPOINT <name>``
     - Destroys a named savepoint, keeping the executed modifications intact.
     - ``RELEASE SAVEPOINT sp1;``

The Autocommit Default
~~~~~~~~~~~~~~~~~~~~~~

In most relational database systems (including MySQL, PostgreSQL interactive psql,
and SQLite), the default connection mode is **``AUTOCOMMIT = ON``**.

* When autocommit is enabled, every individual SQL statement is treated as an
  independent, single-statement transaction that automatically commits immediately
  upon successful execution.
* To group multiple interdependent statements into an atomic unit of work, you
  must explicitly issue ``START TRANSACTION`` or ``BEGIN``, which temporarily
  suspends autocommit until you explicitly call ``COMMIT`` or ``ROLLBACK``.

---

.. _sql-acid-guarantees:

The ACID Properties
-------------------

.. figure:: assets/sql-acid-properties-architecture.svg
   :alt: Four animated panels show all-or-nothing account updates, valid state transitions enforced by constraints, concurrent MVCC snapshot visibility, and write-ahead log flushing before commit acknowledgment.
   :align: center
   :width: 100%
   :class: topic-infographic

   ACID groups transaction changes atomically, preserves declared invariants, controls concurrent visibility according to the selected isolation level, and persists commits through the write-ahead log.

Relational databases deliver transactional reliability through the four **ACID** properties:

1. Atomicity ("All or Nothing")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Atomicity** guarantees that all operations within a transaction execute to completion
as a single indivisible unit, or none of them take effect. There is no such thing
as a "partially applied" transaction in committed storage.

* **Underlying Mechanism**: Relational engines maintain an **Undo Log** (in MySQL InnoDB)
  or record tuple version headers (in PostgreSQL). If a transaction aborts or the
  database crashes mid-execution, the crash-recovery process traverses the undo logs
  to reverse every dirty write made by in-flight transactions.

2. Consistency ("Preserving Invariants")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Consistency** guarantees that a transaction transitions the database strictly from
one legal, valid state to another valid state, preserving all defined schemas,
rules, and domain invariants.

* **Underlying Mechanism**: The database engine evaluates entity constraints
  (``PRIMARY KEY``), referential integrity (``FOREIGN KEY ... REFERENCES``), domain
  constraints (``NOT NULL``, ``CHECK``, data types), and custom triggers. If any
  statement violates an invariant (e.g., an account balance drops below zero where
  ``CHECK (balance >= 0)`` is declared), the transaction cannot commit and must abort.

.. note::

   In application development, *Consistency* in ACID refers to invariant preservation
   within a single database node. This is distinct from *Consistency* in the distributed
   systems CAP theorem, which describes linearizable read-your-writes consensus across
   multiple replicated network nodes.

3. Isolation ("Concurrent Independence")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Isolation** controls how concurrent transactions observe one another's changes.
Depending on the selected level and database engine, an execution may allow some
anomalies or provide serial-equivalent behavior.

* **Underlying Mechanism**: Isolation is enforced through locking mechanisms
  (such as **Two-Phase Locking**) or snapshot isolation algorithms (**Multi-Version
  Concurrency Control**). The selected isolation level and database engine determine
  which anomalies remain possible; the strongest levels aim for serial-equivalent
  execution. See :ref:`SQL Transaction Isolation Levels <sql-isolation-levels-deep-dive>`.

4. Durability ("Survival After Commit")
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Durability** guarantees that once a transaction successfully commits, its state
changes persist permanently on non-volatile storage and will survive subsequent
system crashes, power outages, and operating system restarts.

* **Underlying Mechanism**: Modern databases do not synchronously write entire modified
  data tables to disk on every transaction commit because random disk I/O is too slow.
  Instead, they append a lightweight record of the change to a sequential, append-only
  **Write-Ahead Log (WAL)** (or Redo Log).
* The transaction is acknowledged as committed only after the WAL record is flushed to
  persistent disk using an operating-system ``fsync()`` call. If the system crashes
  moments later while dirty table pages are still sitting in volatile RAM buffer pools,
  the recovery engine replays the WAL to reconstruct the committed state.

.. note::

   The durability boundary depends on the database's storage and replication settings.
   A locally durable commit does not by itself mean an asynchronous replica has already
   received or replayed the WAL record.

---

.. _sql-schedules-and-serializability:

Transaction Schedules and Conflict Serializability
--------------------------------------------------

.. figure:: assets/sql-serializability-precedence-graph.svg
   :alt: Transaction schedules and precedence graph cycle detection illustrating conflict serializability and recoverable schedule constraints.
   :align: center
   :width: 100%
   :class: topic-infographic

   A concurrent schedule is conflict serializable if and only if its precedence graph contains no directed cycles, ensuring equivalence to a serial execution.

When multiple transactions execute concurrently, the database interleaves their
individual read and write operations. The sequence in which these operations execute
is called an execution **schedule**:

* **Serial Schedule**: Transactions execute sequentially, one after another
  (:math:`T_1` runs to completion, then :math:`T_2` runs). Serial schedules are
  trivially consistent, but severely degrade system throughput by underutilizing CPU
  cores and I/O channels.
* **Concurrent Schedule**: Operations from different transactions interleave in time.
* **Serializable Schedule**: A concurrent schedule that produces the exact same
  computational outcome and final database state as *some* non-interleaved serial
  execution.

Conflict Operations
~~~~~~~~~~~~~~~~~~~

Two operations :math:`O_i` and :math:`O_j` in a schedule are in **conflict** if and
only if they satisfy three criteria simultaneously:

1. They belong to **different transactions** (:math:`i \neq j`).
2. They access the **exact same data item** (:math:`X`).
3. At least one of the operations is a **write** (:math:`W(X)`).

Thus, three conflicting operation pairs exist:
* :math:`Read_1(X)` and :math:`Write_2(X)`
* :math:`Write_1(X)` and :math:`Read_2(X)`
* :math:`Write_1(X)` and :math:`Write_2(X)`

(Two concurrent reads :math:`Read_1(X)` and :math:`Read_2(X)` never conflict.)

Testing Conflict Serializability: The Precedence Graph
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Database engines and researchers verify whether a concurrent schedule is conflict
serializable by constructing a **Precedence Graph** (also called a **Serialization Graph**):

1. **Nodes**: Create a vertex for each active transaction (:math:`T_1, T_2, \dots, T_n`).
2. **Directed Edges**: Draw a directed arrow :math:`T_i \to T_j` if an operation of
   :math:`T_i` conflicts with and executes *before* an operation of :math:`T_j`.
3. **The Cycle Theorem**:

   * If the precedence graph has **no directed cycles** (it is a Directed Acyclic Graph,
     DAG), the schedule is **conflict serializable**.
   * Performing a **topological sort** on the acyclic graph yields the equivalent serial
     execution order.
   * If a **directed cycle** exists (e.g., :math:`T_1 \to T_2` on item :math:`X` and
     :math:`T_2 \to T_1` on item :math:`Y`), the schedule is **not serializable**, and
     concurrency anomalies are mathematically guaranteed to occur.

Recoverable Schedules & Cascading Rollbacks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A schedule is **recoverable** if every transaction :math:`T_j` that reads data written
by another transaction :math:`T_i` delays its ``COMMIT`` until *after* :math:`T_i` has
successfully committed.

If :math:`T_j` commits immediately after reading uncommitted changes from :math:`T_i`,
and :math:`T_i` subsequently aborts, the database cannot rollback :math:`T_j` without
violating Durability (since :math:`T_j` was already acknowledged as committed). To
prevent unrecoverable schedules and cascading rollbacks, production engines enforce
**Strict Two-Phase Locking (Strict 2PL)**, holding Exclusive locks until the transaction
officially completes.

---

.. _sql-concurrency-anomalies:

Concurrency Anomalies and Race Conditions
-----------------------------------------

.. figure:: assets/sql-concurrency-anomalies-timeline.svg
   :alt: Detailed timeline illustrating Lost Updates, Dirty Reads, Non-Repeatable Reads, and Phantom Reads between two concurrent transactions.
   :align: center
   :width: 100%
   :class: topic-infographic

   When multiple transactions execute concurrently without sufficient isolation, interleaving read and write operations generate four classic race conditions.

When multiple users or application worker threads read and write shared data
concurrently, their database operations interleave over time. Without appropriate
isolation controls, four distinct data anomalies arise:

1. Lost Update
~~~~~~~~~~~~~~

A **Lost Update** occurs when two concurrent transactions, :math:`T_1` and :math:`T_2`,
read the exact same row with initial value :math:`X`. Both compute an update based on
that initial value, and then both write their results back to the database.

* **Timeline**:
  1. :math:`T_1` reads account balance: \$100.
  2. :math:`T_2` reads account balance: \$100.
  3. :math:`T_1` deposits \$50 and writes: ``balance = 150``.
  4. :math:`T_2` deposits \$100 and writes: ``balance = 200``.
* **Outcome**: :math:`T_2` blindly overwrites :math:`T_1`'s modification. The \$50 deposit
  from :math:`T_1` is completely lost. The final balance is \$200 instead of \$250.
* **Resolution**: Prevented by atomic mathematical updates (``UPDATE accounts SET balance = balance + 50``),
  explicit row locks (``SELECT ... FOR UPDATE``), or Optimistic Concurrency Control.

2. Dirty Read (Uncommitted Dependency)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Dirty Read** occurs when transaction :math:`T_2` reads data that has been modified
by transaction :math:`T_1`, but :math:`T_1` has **not yet committed**.

* **Timeline**:
  1. :math:`T_1` updates customer credit limit from \$1,000 to \$5,000.
  2. :math:`T_2` reads customer credit limit and observes \$5,000.
  3. :math:`T_2` approves a \$4,000 purchase based on this value.
  4. :math:`T_1` encounters an error and issues ``ROLLBACK``.
* **Outcome**: :math:`T_2` made business decisions based on uncommitted "dirty" data
  that never legally existed in the persistent database.
* **Resolution**: Prevented in the ``READ COMMITTED`` isolation level and above.

3. Non-Repeatable Read (Fuzzy Read)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Non-Repeatable Read** occurs when transaction :math:`T_1` reads a specific row,
and then a concurrent transaction :math:`T_2` modifies or deletes that row and commits.
When :math:`T_1` re-reads the exact same row within the same transaction, it observes
different values or discovers the row no longer exists.

* **Timeline**:
  1. :math:`T_1` reads inventory for SKU 101: 5 units remaining.
  2. :math:`T_2` updates SKU 101: sets units to 0, and commits.
  3. :math:`T_1` re-reads SKU 101 to generate an invoice and observes 0 units.
* **Outcome**: A single transaction observes contradictory states for the exact same entity.
* **Resolution**: Prevented in the ``REPEATABLE READ`` and ``SERIALIZABLE`` isolation levels.

4. Phantom Read (Range Anomaly)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Phantom Read** occurs when transaction :math:`T_1` executes a range or predicate
query (e.g., ``WHERE department = 'Sales'``) and obtains a set of matching rows.
Concurrent transaction :math:`T_2` then inserts a new row or updates an existing row
such that it satisfies :math:`T_1`'s filter condition, and commits. When :math:`T_1`
repeats the same query, it discovers newly added "phantom" rows.

* **Timeline**:
  1. :math:`T_1` queries: ``SELECT COUNT(*) FROM employees WHERE salary > 100000;`` (Returns 3).
  2. :math:`T_2` executes: ``INSERT INTO employees (name, salary) VALUES ('Carol', 120000);`` and commits.
  3. :math:`T_1` repeats the query and receives 4.
* **Outcome**: The transaction's working set expands mid-flight due to concurrent inserts.
* **Resolution**: Prevented in ``SERIALIZABLE``, or in ``REPEATABLE READ`` via next-key
  range locking (MySQL InnoDB) or MVCC snapshot isolation (PostgreSQL).

5. Write Skew (Snapshot Invariant Violation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Write Skew** is an advanced concurrency anomaly that occurs when two concurrent
transactions read an overlapping set of rows, verify that a business invariant holds,
and then write modifications to **distinct, non-overlapping rows** that together
break the invariant.

* **The On-Call Doctor Scenario**:

  * **Business Rule**: At least one doctor must be on call at all times in a hospital.
  * Currently, Doctor Alice and Doctor Bob are both on call (count = 2).
  * **Transaction 1 (Alice requests off)**:

    1. Reads: ``SELECT COUNT(*) FROM on_call WHERE status = true;`` (Observes 2).
    2. Because count $\ge 2$, Alice is permitted to go off call.
    3. Updates: ``UPDATE on_call SET status = false WHERE doctor = 'Alice';``
  * **Transaction 2 (Bob requests off simultaneously)**:

    1. Reads: ``SELECT COUNT(*) FROM on_call WHERE status = true;`` (Observes 2 in its snapshot).
    2. Because count $\ge 2$, Bob is permitted to go off call.
    3. Updates: ``UPDATE on_call SET status = false WHERE doctor = 'Bob';``
  * Both transactions commit simultaneously!
* **Outcome**: The hospital now has zero doctors on call, violating the invariant!
* **Why Snapshot Isolation (Repeatable Read) Fails**: Under Snapshot Isolation (used by
  PostgreSQL and Oracle Repeatable Read), a transaction's write is only aborted if another
  committed transaction wrote to the **exact same row** ("first-committer-wins"). Because
  Alice wrote to row A and Bob wrote to row B, neither row collided, so both writes succeeded!
* **Resolution**:

  - **Serializable Isolation**: Enforces dependency tracking and aborts one transaction with a serialization failure.
  - **Pessimistic Row Locking**: Lock all rows checked in the precondition: ``SELECT * FROM on_call WHERE status = true FOR UPDATE;``.
  - **Materialized Conflict**: Enforce the rule via an explicit database table constraint.

---

.. _sql-locking-mechanisms:

Locking Mechanisms and Protocols
--------------------------------

.. figure:: assets/sql-locking-mechanisms-and-2pl.svg
   :alt: Locking mechanisms showing Shared (S) and Exclusive (X) locks, the compatibility matrix, and the Two-Phase Locking lifecycle curve.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relational engines manage concurrent access through lock modes, compatibility rules, and Two-Phase Locking (2PL) protocols.

To protect data items from concurrent corruption, database engines place **locks**
on rows, index pages, or entire tables before reading or writing.

Shared (S) vs. Exclusive (X) Locks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Relational databases define two fundamental lock modes:

1. **Shared (S) Lock (Read Lock)**:
   Acquired before reading a data item. Multiple transactions can hold Shared locks
   on the exact same row simultaneously. A Shared lock permits concurrent readers
   while strictly blocking any writer from acquiring an Exclusive lock.

   In SQL: ``SELECT * FROM accounts WHERE id = 1 FOR SHARE;`` (PostgreSQL) or
   ``SELECT * FROM accounts WHERE id = 1 LOCK IN SHARE MODE;`` (MySQL).

2. **Exclusive (X) Lock (Write Lock)**:
   Acquired before modifying (inserting, updating, deleting) a data item. Only
   **one** transaction can hold an Exclusive lock on a data item at any given time.
   An Exclusive lock blocks all other transactions from acquiring either a Shared
   or an Exclusive lock until the lock holder commits or aborts.

   In SQL: ``SELECT * FROM accounts WHERE id = 1 FOR UPDATE;`` or automatic row
   locks acquired during ``UPDATE`` and ``DELETE`` statements.

Lock Compatibility Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Currently Held Lock
     - Requested Shared (S) Lock
     - Requested Exclusive (X) Lock
   * - **Shared (S) Lock Held**
     - **Compatible (Granted)**: Multiple transactions read simultaneously.
     - **Conflict (Blocked)**: Writer must wait until all S locks are released.
   * - **Exclusive (X) Lock Held**
     - **Conflict (Blocked)**: Reader must wait until the writer commits.
     - **Conflict (Blocked)**: Second writer must wait until the first writer commits.

Two-Phase Locking (2PL)
~~~~~~~~~~~~~~~~~~~~~~~

**Two-Phase Locking (2PL)** is a mathematical concurrency control protocol that
guarantees **conflict-serializability** (meaning the interleaved execution of
transactions produces the exact same outcome as executing them serially one after another).

The 2PL protocol divides each transaction's lock management into two distinct phases:

1. **Growing Phase**:
   * The transaction may acquire new locks (Shared or Exclusive).
   * The transaction is **strictly forbidden from releasing any lock**.
2. **Lock Point**:
   * The point in time when the transaction has acquired the final lock required for its operations.
3. **Shrinking Phase**:
   * The transaction may release existing locks.
   * The transaction is **strictly forbidden from acquiring any new locks**.

Strict 2PL (S2PL) and Cascading Rollbacks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Under basic 2PL, if a transaction releases an Exclusive lock during its shrinking
phase and subsequently aborts, any concurrent transaction that read that uncommitted
data must also abort. This trigger is known as a **cascading abort**.

To eliminate cascading aborts, production database engines implement **Strict 2PL (S2PL)**:
all Exclusive (X) locks acquired during the growing phase are held continuously until
the transaction issues ``COMMIT`` or ``ROLLBACK``.

Deadlocks and Resolution
~~~~~~~~~~~~~~~~~~~~~~~~

A **deadlock** is a circular wait dependency where two or more transactions are blocked,
each waiting for a lock held by the other:

.. code-block:: text

   Transaction 1 holds Lock A, requests Lock B
          │                               ▲
          ▼                               │
   Transaction 2 holds Lock B, requests Lock A

Neither transaction can proceed, and neither will release its lock voluntarily.

The Four Coffman Conditions for Deadlocks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A deadlock can occur if and only if all four **Coffman conditions** hold simultaneously
within the database system:

1. **Mutual Exclusion**: Resources (rows, tables) are held in an exclusive, non-shareable
   mode (Exclusive/X locks).
2. **Hold and Wait**: A transaction holds at least one resource while concurrently waiting
   to acquire additional resources held by other active transactions.
3. **No Preemption**: Resources cannot be forcibly seized from an active transaction; locks
   can only be released voluntarily upon completion.
4. **Circular Wait**: A closed chain of transactions exists such that :math:`T_1` waits for
   a lock held by :math:`T_2`, :math:`T_2` waits for :math:`T_3`, and :math:`T_n` waits for :math:`T_1`.

Deadlock Detection and Handling
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Detection via Wait-For Graphs (WFG)**: Database engines maintain an internal
  directed graph where nodes represent transactions and edges represent active lock requests.
  A directed cycle in the graph indicates an active deadlock.
* **Victim Selection**: When a background deadlock detector thread detects a cycle, it
  selects one transaction as the **deadlock victim** (typically the transaction with
  the lowest undo cost or shortest lifetime), aborts it with an error code
  (PostgreSQL: ``40P01``, MySQL: ``1213``), rolls back its changes, and unblocks the
  remaining transactions.
* **Lock Timeouts**: Engines also enforce wait thresholds (e.g., ``lock_timeout`` in
  PostgreSQL or ``innodb_lock_wait_timeout`` in MySQL) to abort stalled transactions
  if graph detection fails or latency spikes.
* **Consistent Lock Ordering**: Applications prevent circular waits by enforcing a
  strict deterministic order when acquiring multi-row locks (e.g., sorting primary
  keys alphabetically or numerically before issuing ``SELECT ... FOR UPDATE``).

.. note::

   **Architectural Insight: Does Two-Phase Locking (2PL) Prevent Deadlocks?**
   **No.** Two-Phase Locking mathematically guarantees **conflict serializability**,
   meaning it prevents race conditions and data anomalies. However, it does *not*
   prevent deadlocks. In fact, locking protocols inherently introduce the risk of
   circular waits, requiring database engines to continuously detect and resolve them.

---

.. _sql-concurrency-control-paradigms:

Concurrency Control Paradigms: PCC vs. OCC vs. MVCC
---------------------------------------------------

.. figure:: assets/sql-concurrency-control-techniques.svg
   :alt: Architectural comparison of Pessimistic, Optimistic, and Multi-Version Concurrency Control paradigms.
   :align: center
   :width: 100%
   :class: topic-infographic

   Three architectural strategies manage concurrency: Pessimistic locks upfront, Optimistic validates upon commit, and MVCC isolates via immutable tuple snapshots.

Relational databases and application architectures handle concurrent write conflicts
using three distinct paradigms:

1. Pessimistic Concurrency Control (PCC / Lock-Based)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Philosophy**: "Assume conflicts **will** occur."
* **Strategy**: Locks the target data rows before any modification or critical read
  takes place, forcing all other conflicting transactions to wait in a queue.
* **Implementation**: Uses ``SELECT ... FOR UPDATE``, row locks, or table locks.
* **Pros**: 100% deterministic safety; zero aborted transactions due to update collisions.
* **Cons**: Introduces blocking latency; reduces system throughput; creates deadlock risks.
* **Ideal Workload**: High-contention environments where conflicts are frequent, such
  as banking balances, inventory reservation, and flash-sale allocations.

2. Optimistic Concurrency Control (OCC / Validation-Based)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Philosophy**: "Assume conflicts are **rare**."
* **Strategy**: Allows transactions to read and modify data without holding database
  locks. Before committing, the transaction enters a **Validation Phase** to verify
  that no other transaction modified the target rows since they were read.
* **Implementation**: Usually implemented at the application layer by adding an integer
  ``version`` column or updated timestamp to each table:

.. code-block:: sql

   -- 1. Read product and its current version
   SELECT id, stock, version FROM products WHERE id = 101;
   -- Returns stock=5, version=12

   -- 2. Modify in application memory, then execute conditional update
   UPDATE products
   SET stock = stock - 1, version = version + 1
   WHERE id = 101 AND version = 12;

   -- 3. Check affected rows:
   -- If rows_affected == 1: Commit succeeded!
   -- If rows_affected == 0: Another transaction updated the row first. Abort and retry!

* **Pros**: Completely eliminates database lock contention; maximizes read throughput.
* **Cons**: If write contention is high, frequent aborts and retry loops waste CPU cycles.
* **Ideal Workload**: Low-contention web applications, CMS editors, and microservices.

3. Multi-Version Concurrency Control (MVCC / Snapshot-Based)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/sql-mvcc-version-chains-and-bloat.svg
   :alt: MVCC row version chains, snapshot read visibility, and dead tuple accumulation causing table bloat.
   :align: center
   :width: 100%
   :class: topic-infographic

   MVCC isolates concurrent transactions via row version chains; dead tuples must be periodically purged by vacuuming to avoid disk bloat.

* **Philosophy**: "Readers never block writers, and writers never block readers."
* **Strategy**: Instead of overwriting existing table rows in place, the engine keeps
  multiple physical versions (snapshots) of each tuple. When a transaction performs
  an update, it writes a new version of the row while leaving the old version intact
  for active readers.
* **Row Version Chains in Action**:

  Consider an account balance updated from \$500 to \$400, then to \$350:
  * Version 1 (:math:`v_1`): ``balance = 500`` (``xmin = 100``, ``xmax = 105``)
  * Version 2 (:math:`v_2`): ``balance = 400`` (``xmin = 105``, ``xmax = 112``)
  * Version 3 (:math:`v_3`): ``balance = 350`` (``xmin = 112``, ``xmax = 0``, Live)
  A long-running read query started at transaction timestamp 102 continues reading
  :math:`v_1` without acquiring any read locks, while new transactions immediately observe
  the live :math:`v_3` tuple.
* **Engine Implementations**:

  - **PostgreSQL**: Adds hidden header attributes to every tuple: ``xmin`` (transaction ID that created the tuple) and ``xmax`` (transaction ID that deleted or replaced it). A transaction only reads tuples that were committed prior to its snapshot boundary.
  - **MySQL InnoDB**: Modifies the clustered index in place, while recording older versions as delta records inside an **Undo Tablespace** and building in-memory **Read Views** for consistent snapshot reads.
* **Garbage Collection**: Because older versions accumulate, engines run background
  cleanup threads (PostgreSQL ``VACUUM`` / autovacuum daemon, InnoDB undo purge threads)
  to reclaim storage from obsolete ("dead") tuples once no active transaction requires them.

Operational Diagnostics: Why Do PostgreSQL Tables Bloat?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Table bloat occurs when physical disk storage consumed by a table or its indexes grows
dramatically even though the active row count remains constant:

* **The Root Cause (VACUUM Starvation)**: In PostgreSQL, an ``UPDATE`` or ``DELETE``
  does not free disk space immediately; it writes a new tuple and marks the old tuple
  as "dead" using ``xmax``. The ``VACUUM`` daemon can only reclaim a dead tuple if
  **no active transaction in the entire database has a snapshot older than the tuple's
  deletion timestamp**.
* **The Long-Running Transaction Trap**: If an analytical query, uncommitted migration,
  or abandoned ORM session (``idle in transaction``) runs for hours, it holds the
  database-wide **transaction horizon** stationary. As other transactions perform updates,
  millions of dead tuples accumulate in table disk pages because ``VACUUM`` is legally
  forbidden from removing them.
* **Resolution**:

  - Monitor and terminate abandoned connections using ``pg_stat_activity``: ``SELECT pid, state, now() - xact_start AS duration FROM pg_stat_activity WHERE state = 'idle in transaction';``
  - Configure aggressive autovacuum thresholds for high-churn tables (``autovacuum_vacuum_scale_factor = 0.05``).
  - Reclaim physical disk bloat after clearing the horizon using ``pg_repack`` or ``VACUUM FULL``.

---

.. _sql-isolation-levels-deep-dive:

SQL Transaction Isolation Levels
--------------------------------

.. figure:: assets/sql-isolation-levels-and-tradeoffs.svg
   :alt: ANSI SQL-92 transaction isolation levels matrix comparing anomaly prevention and concurrency performance trade-offs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Higher isolation levels eliminate concurrency anomalies at the expense of locking overhead and transaction retry handling.

The ANSI/ISO SQL-92 standard defines four standardized transaction isolation
levels. Each level provides a distinct trade-off between strict data consistency
and concurrent processing throughput:

.. list-table::
   :header-rows: 1
   :widths: 22 18 20 20 20

   * - Isolation Level
     - Dirty Read
     - Non-Repeatable Read
     - Phantom Read
     - Default Database Engines
   * - **Read Uncommitted**
     - Allowed (Occurs)
     - Allowed (Occurs)
     - Allowed (Occurs)
     - Rarely used in production
   * - **Read Committed**
     - **Prevented**
     - Allowed (Occurs)
     - Allowed (Occurs)
     - **PostgreSQL, Oracle, Microsoft SQL Server**
   * - **Repeatable Read**
     - **Prevented**
     - **Prevented**
     - Allowed (SQL-92) / Prevented (MVCC)
     - **MySQL InnoDB**
   * - **Serializable**
     - **Prevented**
     - **Prevented**
     - **Prevented**
     - Core financial ledgers / Strict compliance

Detailed Level Analysis
~~~~~~~~~~~~~~~~~~~~~~~

1. Read Uncommitted
^^^^^^^^^^^^^^^^^^^
The lowest isolation level. A transaction can read uncommitted data written by
other active transactions. While it offers maximum throughput and zero lock waits,
it permits Dirty Reads, Non-Repeatable Reads, and Phantom Reads. In practice,
modern database engines rarely use this level.

2. Read Committed
^^^^^^^^^^^^^^^^^
Guarantees that a transaction observes only committed data, completely eliminating
Dirty Reads. In MVCC systems (such as PostgreSQL), **each individual query** within
the transaction takes a fresh snapshot of the database at the moment the query begins.
As a result, if a concurrent transaction commits updates between two queries in the
same transaction, the second query will observe those new changes (Non-Repeatable Reads remain possible).

3. Repeatable Read
^^^^^^^^^^^^^^^^^^
Guarantees that all reads within the transaction observe the **same consistent snapshot**
established when the first query in the transaction began. Even if other transactions
commit modifications to those rows, the transaction continues to observe its original snapshot.

* In the SQL-92 standard, Repeatable Read theoretically permits Phantom Reads.
* However, in modern engines like **PostgreSQL** (via snapshot visibility rules) and
  **MySQL InnoDB** (via Next-Key index range locking), Repeatable Read prevents
  standard Phantom Reads as well!

4. Serializable
^^^^^^^^^^^^^^^
The highest and strictest isolation level. Guarantees that concurrent transactions
execute with behavior equivalent to executing them one after another in some serial order.

* Completely eliminates all anomalies, including **Write Skew** (where two transactions
  evaluate an invariant across separate rows simultaneously and commit contradictory changes).
* In PostgreSQL, this is implemented as **Serializable Snapshot Isolation (SSI)**, which
  tracks read-write dependencies (SIREAD locks) and aborts any transaction that would
  induce a serialization anomaly with error code ``40001`` (serialization failure).
  Applications using Serializable isolation **must implement automated retry loops**.

Setting Isolation Levels in SQL
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: sql

   -- Set session isolation level for subsequent transactions
   SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;

   -- Set isolation level for the immediate next transaction only
   SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
   BEGIN;
   -- Critical operations execute under strict serializability
   COMMIT;

Production Architecture: Isolation Selection for Payment Systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When architecting financial ledgers, double-entry bookkeeping, or payment processing
gateways, engineering teams must evaluate two competing isolation architectures:

1. **Option A: Serializable with Automated Retries**:

   * **Mechanics**: Execute all payment operations under ``SERIALIZABLE`` isolation.
   * **Advantage**: 100% mathematical guarantee against all race conditions, lost updates,
     and write skews without requiring manual locking code.
   * **Requirement**: The application layer **must** wrap transactions in retry loops with
     exponential backoff and jitter to catch and replay serialization failures (PostgreSQL ``40001``).
2. **Option B: Read Committed + Pessimistic Row Locking (``SELECT ... FOR UPDATE``)**:

   * **Mechanics**: Keep the session at ``READ COMMITTED`` for high baseline concurrency,
     but explicitly acquire exclusive row locks on the account balance rows:
     ``SELECT balance FROM accounts WHERE id = 'acc_101' FOR UPDATE;``
   * **Advantage**: Eliminates retry storms under heavy contention by queuing transfers
     deterministically; avoids false serialization aborts from un-conflicting background queries.
   * **Pairing**: Always pair with unique **Idempotency Keys** (e.g., ``payment_intent_id``)
     stored in an ``idempotency_keys`` table with a ``PRIMARY KEY`` to prevent duplicate
     payment charges on client network timeouts.

---

.. _sql-wal-and-crash-recovery:

Write-Ahead Logging (WAL) and Crash Recovery
--------------------------------------------

.. figure:: assets/sql-wal-and-crash-recovery-aries.svg
   :alt: Write-Ahead Logging protocol, asynchronous page flushing, checkpointing, and the three-phase ARIES recovery algorithm.
   :align: center
   :width: 100%
   :class: topic-infographic

   Write-Ahead Logging ensures Durability via sequential disk appends; ARIES crash recovery reconstructs database state through Analysis, Redo, and Undo phases.

A relational database must guarantee transaction **Durability** even if the host server
loses power, suffers a kernel panic, or crashes milliseconds after acknowledging a
successful ``COMMIT``.

The Write-Ahead Logging (WAL) Protocol
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Writing updated 8KB or 16KB data pages directly to their persistent storage files on
every ``COMMIT`` is catastrophic for performance because modified rows are scattered
randomly across disk blocks, causing severe disk write amplification and latency.

Modern relational engines resolve this via the **Write-Ahead Logging (WAL)** protocol:

1. **Sequential Append**: When a row is inserted, updated, or deleted, the change is
   applied to the dirty page cached in RAM (the **Buffer Pool**), and a compact log record
   describing the modification is appended to an in-memory **WAL Buffer**.
2. **Synchronous Flush on Commit**: When the client issues ``COMMIT``, the database
   synchronously flushes only the WAL buffer to non-volatile disk via an ``fsync()``
   system call. Because WAL writes are strictly sequential and append-only, disk heads
   or SSD controllers write the log records in fractions of a millisecond.
3. **Asynchronous Background Page Writing**: The actual dirty table and index pages
   in the buffer pool are written out to disk lazily in the background by dedicated
   writer processes (e.g., PostgreSQL Background Writer, MySQL InnoDB Page Cleaner).
4. **Checkpoints**: To prevent the WAL log from growing infinitely and to bound recovery
   time after a restart, the database periodically establishes a **Checkpoint**. During a
   checkpoint, all currently dirty buffer pool pages are flushed to disk, and a checkpoint
   record is written to the WAL. All WAL logs older than the checkpoint can then be safely
   recycled or archived.

The ARIES Crash Recovery Algorithm
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a crashed database server restarts, its crash recovery subsystem (standardly
based on IBM's **ARIES** recovery algorithm) executes three sequential recovery phases:

1. **Analysis Phase**:

   * Scans the Write-Ahead Log **forward** starting from the last valid checkpoint record.
   * Reconstructs the internal state of the **Dirty Page Table (DPT)** and the **Active
     Transaction Table (ATT)** to determine which transactions were uncommitted (the "losers")
     at the exact moment of the crash.
2. **Redo Phase (Repeat History)**:

   * Scans the log **forward** from the oldest un-flushed log sequence number identified
     during the Analysis Phase.
   * Re-executes every logged modification (both committed and uncommitted) to restore
     the database pages to the exact physical state they had at the instant of failure.
     This restores the full effects of all committed transactions (guaranteeing **Durability**).
3. **Undo Phase**:

   * Scans the log **backward** from the point of the crash.
   * Reverses and rolls back all operations performed by active transactions that were still
     uncommitted when the system went down.
   * Restores the database to a clean, consistent state (guaranteeing **Atomicity**).

.. note::

   **Storage I/O Mechanics: Why Not Just Write Data Pages Directly on Commit?**
   Page writes are **random and high-latency**; appending to the WAL log is **sequential
   and fast**. An update to an ``accounts`` table may touch scattered index leaves and table
   blocks across gigabytes of disk. Writing those randomly requires multiple disk seeks.
   Appending a 120-byte change vector to the WAL log requires only one contiguous sequential
   write. Dirty data pages can then be coalesced and written lazily in background batches.

---

.. _sql-transactions-best-practices:

Production Engineering Best Practices
-------------------------------------

To achieve high concurrency, low latency, and rock-solid data integrity in production:

1. Keep Transactions Short and Focused
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Every millisecond a transaction remains open, it holds database connections, locks
target rows, and prevents MVCC garbage collection (such as PostgreSQL ``VACUUM``)
from reclaiming dead tuple storage.

* Perform complex computational logic, JSON formatting, or hashing **before** opening
  the transaction boundary.
* Group only the DML queries that must succeed or fail together.

2. Never Include External Network Calls Inside Transactions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Never make third-party HTTP requests, invoke REST APIs, call microservices, or send
emails while holding an open database transaction:

.. code-block:: python

   # BAD PRACTICE: Holds DB locks during slow third-party API calls
   with db.transaction():
       order.status = "PROCESSING"
       order.save()
       payment_gateway.charge(order.total)  # Network latency or timeout blocks DB!
       order.status = "PAID"
       order.save()

   # RECOMMENDED PRACTICE: Charge first, then commit state in short transaction
   charge_id = payment_gateway.charge(order.total)
   with db.transaction():
       order.payment_reference = charge_id
       order.status = "PAID"
       order.save()

3. Index Columns Used in Transaction Predicates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
When executing ``UPDATE``, ``DELETE``, or ``SELECT ... FOR UPDATE``, the database engine
locks the matching rows using the available index. If the predicate column lacks an
index, the engine is forced to perform a **full table scan**, which escalates row locks
into full-table locks or broad index-gap locks, causing severe lock contention across
the entire application.

4. Acquire Locks in Consistent Deterministic Order
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
To prevent circular deadlocks between concurrent transfers, sort the primary keys
before acquiring locks:

.. code-block:: python

   def transfer_funds(account_from_id, account_to_id, amount):
       # Sort account IDs to enforce a globally deterministic lock acquisition order
       first_id, second_id = sorted([account_from_id, account_to_id])

       with db.transaction():
           acc1 = Account.objects.select_for_update().get(id=first_id)
           acc2 = Account.objects.select_for_update().get(id=second_id)
           # Deduct and credit funds safely without deadlock risk...

5. Implement Retry Loops for Serialization and Deadlock Failures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Under high concurrency, serialization failures (``40001``) and deadlocks (``40P01``)
are normal engine signaling mechanisms rather than permanent software bugs. Always
wrap transactions that use ``SERIALIZABLE`` or pessimistic locking in an exponential
backoff retry loop:

.. code-block:: python

   import time
   import random

   def execute_transaction_with_retry(max_retries=5):
       for attempt in range(max_retries):
           try:
               with db.transaction():
                   # Transactional work...
                   return
           except (OperationalError, SerializationFailure) as exc:
               if attempt == max_retries - 1:
                   raise exc
               # Exponential backoff with jitter to prevent stampedes
               sleep_time = (0.05 * (2 ** attempt)) + random.uniform(0.01, 0.05)
               time.sleep(sleep_time)

---

.. _sql-transactions-verification:

Verification and Hands-On Testing
---------------------------------

Two-Session Terminal Verification Script
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To observe transaction isolation and locking behavior firsthand, open two separate
database client terminal sessions (**Session 1** and **Session 2**) connected to
the same database:

.. code-block:: sql

   -- Setup test schema and seed data
   CREATE TABLE inventory (
       id INT PRIMARY KEY,
       item_name VARCHAR(50),
       quantity INT
   );
   INSERT INTO inventory VALUES (1, 'Mechanical Keyboard', 10);

**Test A: Lock Blocking in Action**

.. code-block:: sql

   -- [Session 1]: Acquire Exclusive lock
   BEGIN;
   SELECT * FROM inventory WHERE id = 1 FOR UPDATE;
   -- Session 1 holds X lock on row 1

   -- [Session 2]: Attempt to update same row
   BEGIN;
   UPDATE inventory SET quantity = 5 WHERE id = 1;
   -- Session 2 immediately blocks and pauses, waiting for Session 1!

   -- [Session 1]: Release lock
   COMMIT;
   -- Session 2 immediately unblocks, completes its update, and returns!

   -- [Session 2]: Finalize changes
   COMMIT;

Inspecting Active Locks in PostgreSQL
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To diagnose blocked sessions and active lock holders in PostgreSQL:

.. code-block:: sql

   -- Query blocked queries, lock modes, and waiting processes
   SELECT
       blocked_locks.pid     AS blocked_pid,
       blocked_activity.usename  AS blocked_user,
       blocking_locks.pid    AS blocking_pid,
       blocking_activity.usename AS blocking_user,
       blocked_activity.query    AS blocked_statement,
       blocking_activity.query   AS blocking_statement
   FROM  pg_catalog.pg_locks         blocked_locks
   JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
   JOIN pg_catalog.pg_locks         blocking_locks
       ON blocking_locks.locktype = blocked_locks.locktype
       AND blocking_locks.database IS NOT DISTINCT FROM blocked_locks.database
       AND blocking_locks.relation IS NOT DISTINCT FROM blocked_locks.relation
       AND blocking_locks.page IS NOT DISTINCT FROM blocked_locks.page
       AND blocking_locks.tuple IS NOT DISTINCT FROM blocked_locks.tuple
       AND blocking_locks.virtualxid IS NOT DISTINCT FROM blocked_locks.virtualxid
       AND blocking_locks.transactionid IS NOT DISTINCT FROM blocked_locks.transactionid
       AND blocking_locks.classid IS NOT DISTINCT FROM blocked_locks.classid
       AND blocking_locks.objid IS NOT DISTINCT FROM blocked_locks.objid
       AND blocking_locks.objsubid IS NOT DISTINCT FROM blocked_locks.objsubid
       AND blocking_locks.pid != blocked_locks.pid
   JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
   WHERE NOT blocked_locks.granted;

Inspecting InnoDB Locks in MySQL
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In MySQL 8.0+, inspect active locks and transaction waits through the Performance Schema:

.. code-block:: sql

   -- View active InnoDB data locks
   SELECT
       ENGINE_TRANSACTION_ID,
       LOCK_TYPE,
       LOCK_MODE,
       LOCK_STATUS,
       LOCK_DATA
   FROM performance_schema.data_locks;

   -- View transactions waiting on locks
   SELECT
       r.trx_id waiting_trx_id,
       r.trx_mysql_thread_id waiting_thread,
       b.trx_id blocking_trx_id,
       b.trx_mysql_thread_id blocking_thread
   FROM performance_schema.data_lock_waits w
   JOIN information_schema.innodb_trx b ON b.trx_id = w.blocking_engine_transaction_id
   JOIN information_schema.innodb_trx r ON r.trx_id = w.requesting_engine_transaction_id;

---

.. _sql-transactions-troubleshooting:

Troubleshooting Common Issues
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Error / Symptom
     - Root Cause
     - Resolution
   * - **Deadlock Detected**
       (``40P01`` in Postgres,
       ``1213`` in MySQL)
     - Two concurrent transactions attempted to acquire locks in opposing or un-sorted order.
     - Sort primary keys before locking; enforce deterministic acquisition orders; implement automatic retry logic with backoff.
   * - **Lock Wait Timeout Exceeded**
       (``1205`` in MySQL,
       ``lock_timeout`` in Postgres)
     - A transaction held an exclusive lock for longer than the engine's configured lock timeout limit.
     - Keep transactions brief; remove external I/O from transactions; index filter predicates; investigate long-running analytical queries.
   * - **Serialization Failure**
       (``40001`` in Postgres / SSI)
     - Two concurrent transactions committed overlapping read-write dependencies under Serializable isolation.
     - Expected engine behavior under Serializable isolation. Catch exception in application code and retry transaction immediately.
   * - **Excessive Table Bloat / Slow VACUUM**
     - An idle or forgotten transaction left open (``idle in transaction``) prevents the engine from reclaiming obsolete dead tuples.
     - Terminate stale connections with ``idle_in_transaction_session_timeout``; ensure application connection pools release connections after use.

---

Related Topics
--------------

* :doc:`index`: Relational data modeling, constraints, indexes, views, and normalization.
* :doc:`../backend/concurrency`: Application-level concurrency, race condition mitigation, CAS primitives, thread pools, and distributed fencing tokens.
* :doc:`../postgres/index`: PostgreSQL operations, physical storage, and spatial extensions.
* :doc:`../system_analysis_and_design/database`: Database selection, distributed partitioning, and scalar vs. vector storage architectures.
* :ref:`sql-normalization`: Preventing insertion, update, and deletion anomalies through 1NF–3NF normalization.

References
----------

* `PostgreSQL Transaction Isolation Documentation <https://www.postgresql.org/docs/current/transaction-iso.html>`__
* `PostgreSQL Explicit Locking Documentation <https://www.postgresql.org/docs/current/explicit-locking.html>`__
* `MySQL 8.4 InnoDB Locking and Transaction Model <https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-transaction-model.html>`__
* `ANSI/ISO SQL-92 Specification (ISO/IEC 9075:1992) <https://www.iso.org/standard/16668.html>`__
