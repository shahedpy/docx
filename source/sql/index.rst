SQL
===

Examples use MySQL-style SQL, including ``AUTO_INCREMENT`` and ``DATE_FORMAT``.
Check dialect and version support before adapting them to PostgreSQL or SQLite.
For a practical design sequence with PostgreSQL examples, see
:ref:`sql-schema-design-workflow`.

For a quick reference, start with :ref:`sql-table-commands` and
:ref:`sql-select-clauses`. Then follow the examples for :ref:`sql-join-types`,
:ref:`sql-aggregation`, and :ref:`sql-result-pagination`.

Relational model
----------------

A **relational database management system (RDBMS)** stores and manages data
using the relational model. Data is organized into named tables (relations):
each row is a record, and each column is a named attribute with a defined data
type. A schema declares the table structure and its rules. SQL is used to
define that structure and to query or change the stored rows.

Rows have no guaranteed order when read; use ``ORDER BY`` when the result must
be sorted. Examples of relational database engines include MySQL, PostgreSQL,
Oracle Database, Microsoft SQL Server, and SQLite.

.. figure:: assets/sql-dbms-architectural-advantages.svg
   :alt: Architectural breakdown of the core pillars of a DBMS: redundancy control, declarative data integrity, safe concurrency, crash recovery via WAL, security controls, and two-tier data independence.
   :align: center
   :width: 100%
   :class: topic-infographic

   A DBMS replaces ad-hoc file storage with declarative integrity, ACID concurrency, durable crash recovery, and multi-tier data independence.

Core Architectural Advantages of a DBMS
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern software applications rely on database management systems rather than
flat files or custom file serialization formats because a DBMS provides six
fundamental architectural guarantees:

1. **Redundancy Control**: Enforces a single canonical copy for each piece of
   business data, eliminating the synchronization bugs, conflicting records,
   and storage bloat inherent in multi-file systems.
2. **Declarative Integrity**: Enforces structural invariants directly within the
   engine using declarative constraints (``PRIMARY KEY``, ``FOREIGN KEY``,
   ``NOT NULL``, and ``CHECK``), preventing corrupted or orphan data from
   entering the persistent store.
3. **Safe Multi-User Concurrency**: Coordinates simultaneous reads and writes
   from hundreds or thousands of clients via transaction isolation, preventing
   race conditions such as lost updates or dirty reads.
4. **Crash Recovery & Durability**: Survives sudden power losses, kernel panics,
   and process crashes by logging changes to an append-only Write-Ahead Log
   (WAL) before updating data pages, accompanied by periodic checkpoints.
5. **Security and Access Control**: Governs user authentication, Role-Based
   Access Control (RBAC), privilege grants, and fine-grained row-level security
   (RLS).
6. **Data Independence (Two-Tier Abstraction)**:

   * **Physical Data Independence**: The physical storage architecture—including
     file layouts, disk page sizes, clustering, and B-Tree indexes—can be modified
     or re-tuned without requiring changes to logical table schemas or application
     queries.
   * **Logical Data Independence**: The logical schema (such as decomposing tables
     during normalization or adding new columns) can evolve without breaking legacy
     applications, typically achieved by providing database **views** as stable
     abstraction layers.

Common RDBMS capabilities include:

* Keys and constraints that protect data integrity and connect related tables;
  see :ref:`sql-keys-and-constraints`.
* Transactions that group changes into a commit or rollback; see
  :ref:`sql-transaction`.
* Indexes that can speed up selected lookups, at the cost of storage and
  additional work when data changes; see :ref:`sql-indexes`.
* Normalization techniques that reduce repeated facts and update anomalies;
  see :ref:`sql-normalization`.
* Transactions that guarantee atomic execution, ACID properties, and isolation;
  see :doc:`transactions_and_concurrency`.
* User roles and privileges in many systems. Concurrent sessions are also
  common, but access-control features and transaction-isolation behavior vary
  by engine and configuration; see :ref:`sql-transaction`.

Progressive Curriculum: 16 Core Database Concepts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To master relational database theory, storage engine internals, and distributed data systems,
follow the 16 progressive milestones organized from foundational schemas to advanced distributed
mechanics:

.. list-table:: 16 Core Database Management Concepts
   :header-rows: 1
   :widths: 8 27 30 35

   * - #
     - Milestone
     - Core Architectural Focus
     - Canonical Guide Location
   * - **01**
     - **Why a DBMS**
     - Redundancy control, declarative integrity, two-tier data independence
     - :ref:`Core Architectural Advantages of a DBMS <sql-keys-and-constraints>`
   * - **02**
     - **Keys & Constraints**
     - Super keys, candidate keys, minimality theorem, composite keys
     - :ref:`The Relational Key Hierarchy <sql-keys-and-constraints>`
   * - **03**
     - **ER Model to Tables**
     - Cardinalities (1:1, 1:N, M:N), junction tables, bidirectional follower graphs
     - :ref:`Mapping Conceptual ER Models to Relational Schemas <sql-keys-and-constraints>`
   * - **04**
     - **Normalization & BCNF**
     - Functional dependencies, 1NF–3NF progression, BCNF determinant strictness
     - :ref:`Normalization and Anomaly Prevention <sql-normalization>`
   * - **05**
     - **ACID Guarantees**
     - Atomicity, Consistency, Isolation, Durability via write-ahead logging
     - :ref:`The ACID Properties <sql-transactions-and-concurrency>`
   * - **06**
     - **Serializability**
     - Interleaved schedules, conflict operations, precedence graph cycle detection
     - :ref:`Transaction Schedules and Conflict Serializability <sql-transactions-and-concurrency>`
   * - **07**
     - **Concurrency Problems**
     - Lost update, dirty read, fuzzy read, phantom reads, write skew
     - :ref:`Concurrency Anomalies and Race Conditions <sql-transactions-and-concurrency>`
   * - **08**
     - **Isolation Levels**
     - ANSI SQL levels, PostgreSQL/MySQL engine variances, payment isolation
     - :ref:`SQL Transaction Isolation Levels <sql-transactions-and-concurrency>`
   * - **09**
     - **Locking & Deadlocks**
     - Shared/Exclusive locks, 2PL, Strict 2PL, 4 Coffman conditions, Wait-For Graphs
     - :ref:`Locking Mechanisms and Protocols <sql-transactions-and-concurrency>`
   * - **10**
     - **MVCC & Table Bloat**
     - Row version chains, non-blocking reads, VACUUM starvation, table bloat
     - :ref:`Multi-Version Concurrency Control (MVCC) <sql-transactions-and-concurrency>`
   * - **11**
     - **Indexing Architecture**
     - B+ Tree anatomy, high fan-out, linked leaves for range scans, clustered layouts
     - :ref:`Indexes and B+ Tree Architecture <sql-indexes>`
   * - **12**
     - **How a Query Runs**
     - 4-stage pipeline (Parse, Rewrite, CBO, Execute), Join algorithms, EXPLAIN
     - :ref:`The Physical Query Execution Pipeline and Optimizer <sql-query-execution-order>`
   * - **13**
     - **WAL & Crash Recovery**
     - Sequential log append, checkpoints, ARIES 3-phase recovery (Analysis, Redo, Undo)
     - :ref:`Write-Ahead Logging and Crash Recovery <sql-transactions-and-concurrency>`
   * - **14**
     - **SQL vs. NoSQL**
     - Relational vs Key-Value, Document, Wide-Column, Graph; ACID in NoSQL
     - :ref:`SQL vs NoSQL Paradigms <sql-vs-nosql>`
   * - **15**
     - **CAP & PACELC**
     - Network partitions (Availability vs Consistency) and normal state (Latency vs Consistency)
     - :ref:`Distributed Systems Guarantees: CAP and PACELC Theorems <sql-vs-nosql>`
   * - **16**
     - **Replication & Sharding**
     - Primary-replica sync/async, horizontal sharding, consistent hashing, replication lag
     - :ref:`Database Scalability: Replication and Horizontal Sharding <sql-vs-nosql>`

.. _sql-common-data-types:

Common Data Types
-----------------

- ``INT`` stores whole numbers.
- ``DECIMAL(p, s)`` stores exact decimal values, such as money.
- ``VARCHAR(n)`` stores variable-length text up to ``n`` characters.
- ``CHAR(n)`` stores fixed-length text.
- ``DATE`` stores a calendar date.
- ``DATETIME`` stores date and time.
- ``BOOLEAN`` stores true/false values, often represented internally as
  database-specific numeric or boolean types.

Choose a type according to the meaning of the value and the operations it needs:

- Store phone numbers, postal codes, and other digit-shaped identifiers as
  text so leading zeros and meaningful prefixes such as ``+`` survive.
  Apply format rules separately and use a length limit when the domain
  specifies one.
- Use ``date`` for a birthday or another calendar date. In PostgreSQL, use
  ``timestamptz`` for an instant such as a payment. PostgreSQL displays that
  instant in the session time zone. Store an IANA time zone name separately
  if the original zone matters to scheduling or display.
- Use ``boolean`` for a true/false field. Decide whether an unknown state
  belongs in the model before making the column nullable or setting a default.
- Use ``numeric(p, s)`` for exact decimal amounts when the precision and
  scale are known. An integer count of minor units is another option when
  the currency and scale are defined.

.. _sql-keys-and-constraints:

Keys and Constraints
--------------------

.. figure:: assets/sql-relational-keys-hierarchy.svg
   :alt: Relational keys hierarchy diagram showing nested containment from unbounded super keys to minimal candidate keys, designated primary keys, alternate keys, and foreign keys.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relational keys form a strict hierarchy based on uniqueness and minimality, enforcing entity and referential integrity.

**Constraints** are declarative rules enforced by the database engine on table
columns to preserve data accuracy, consistency, and reliability across all insert,
update, and delete operations.

The Relational Key Hierarchy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A clear understanding of relational keys is fundamental to relational database
theory and production schema design:

* **Super Key**: Any set of one or more columns that collectively identifies a
  row uniquely within a relation. A super key may contain extraneous, non-essential
  columns.
* **Candidate Key**: A **minimal super key**. If any single column is removed from
  a candidate key, the remaining columns no longer uniquely identify every row. A
  table may have multiple candidate keys.
* **Primary Key (PK)**: The single candidate key selected by the database architect
  to serve as the official unique row identifier. It strictly prohibits ``NULL``
  values and enforces uniqueness.
* **Alternate Key**: Any candidate key that was *not* chosen as the primary key.
  Use ``UNIQUE`` and ``NOT NULL`` to enforce an alternate key in SQL.
* **Foreign Key (FK)**: A column or group of columns that references a primary or
  unique candidate key in another table, establishing **referential integrity**.
* **Composite Key**: A key composed of two or more columns (common in many-to-many
  junction tables such as ``(student_id, course_id)``).

.. code-block:: text

   Example Relation:
   students(roll_no PK, email UNIQUE, name, dept_id FK)

   Super Keys:
   {roll_no}, {email}, {roll_no, name}, {email, name}, {roll_no, email, dept_id} ...

   Candidate Keys (Minimal uniqueness):
   {roll_no}, {email}

   Primary Key (Selected candidate key):
   roll_no (enforces UNIQUE + NOT NULL)

   Alternate Key (Unselected candidate key):
   email (enforced via UNIQUE constraint)

   Foreign Key (Referential link):
   dept_id REFERENCES departments(dept_id)

.. note::

   **The Minimality Principle**: Every candidate key is a super key, but not every
   super key is a candidate key. A super key can be arbitrarily widened with redundant
   attributes (such as ``{roll_no, name, age}``), whereas a candidate key must satisfy
   strict minimality—no proper subset can uniquely identify the tuple.

Primary Key
~~~~~~~~~~~

A primary key uniquely identifies each row in a table. It implicitly enforces
both ``UNIQUE`` and ``NOT NULL`` constraints. A table can have only one primary key,
though it may consist of multiple columns (a **composite primary key**).

.. code:: sql

   CREATE TABLE Customers (
     id int NOT NULL AUTO_INCREMENT,
     name varchar(55) NOT NULL,
     PRIMARY KEY (id)
   );

.. _sql-row-identity:

Natural and Surrogate Keys
^^^^^^^^^^^^^^^^^^^^^^^^^^

Choose a primary key that stays stable across the row's lifecycle. A **natural
key** comes from the business domain and can work when it is compact, always
present, unique, and effectively immutable. An email address can change, so
use a **surrogate key** for references and enforce email uniqueness separately
when the business rule requires it. Changing the email then leaves foreign
keys untouched. Reserve identifiers for the entities they were issued to.

.. figure:: assets/sql-stable-row-identity.svg
   :alt: A user's email changes from old@example.org to new@example.org while two orders keep referring to the same user ID, 42.
   :align: center
   :width: 100%
   :class: topic-infographic

   Two orders keep the same foreign key after an email change because the user ID stays fixed.

In PostgreSQL, a ``bigint`` identity is a compact choice when a database
assigns IDs. A ``uuid`` can be generated independently across writers and
takes wider storage in keys and indexes. PostgreSQL 18 added ``uuidv7()``,
which generates time-ordered UUIDs. Use ``DEFAULT uuidv7()`` for database-side
assignment or supply IDs from the application when writers need to assign
them before connecting to the database. For generator trade-offs across
services, see :ref:`system-design-distributed-id-generation`.

.. code-block:: sql

   CREATE TABLE users (
     id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
     email text NOT NULL UNIQUE
   );

Decide whether the business treats email case variants as the same address
and enforce uniqueness on the corresponding canonical value. An identity
sequence generates IDs, while the primary key enforces uniqueness.

Foreign Key
~~~~~~~~~~~

A foreign key enforces **referential integrity** by ensuring a column's value
matches an existing primary or unique key in another table (or is ``NULL``):

.. code:: sql

   CREATE TABLE PhoneNumbers (
     id int NOT NULL AUTO_INCREMENT,
     customer_id int NOT NULL,
     number varchar(55) NOT NULL,
     type varchar(55),
     PRIMARY KEY (id),
     FOREIGN KEY (customer_id) REFERENCES Customers(id)
       ON DELETE CASCADE
       ON UPDATE CASCADE
   );

.. _sql-er-mapping:

Mapping Conceptual ER Models to Relational Schemas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/sql-er-to-relational-mapping.svg
   :alt: Mapping conceptual ER models to physical relational schemas, covering cardinalities, junction tables, and social follower graphs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Conceptual entities map to relational tables, attributes map to typed columns, and relationships map to foreign keys or junction tables.

Translating conceptual Entity-Relationship (ER) diagrams into concrete relational
schemas follows systematic transformation rules:

1. **Entity to Table**: Each independent real-world entity becomes a named relational table.
2. **Attribute to Column**: Each property of an entity becomes a column with an appropriate SQL data type.
3. **Relationship to Foreign Key or Junction Table**: Depending on relationship cardinality,
   the relationship is either embedded as a foreign key column or isolated into a junction table.

Cardinality Implementations
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Common relationship cardinalities
   :header-rows: 1
   :widths: 20 42 38

   * - Relationship
     - Meaning
     - Typical relational design
   * - **One-to-one (1:1)**
     - Each row can be linked to at most one row in the other table.
     - A foreign key with a ``UNIQUE`` constraint on either referencing table.
   * - **One-to-many (1:N)**
     - One parent row can be linked to many child rows.
     - Store a foreign key strictly on the child ("many") table (e.g., ``orders.customer_id``).
   * - **Many-to-one (N:1)**
     - Many rows on one side can refer to one row on the other side.
     - The same one-to-many relationship viewed from the child side.
   * - **Many-to-many (N:M)**
     - Rows on either side can be linked to many rows on the other side.
     - Use a **junction table** with a foreign key to each parent and a key that identifies the relationship.
   * - **Weak Entity**
     - An entity that cannot exist without its parent entity.
     - Primary key includes the parent identifying entity's primary key as a composite key.

For example, one course can have many students, while each student points to
one course. That is one-to-many from ``courses`` to ``students``, and
many-to-one from ``students`` to ``courses``:

.. code-block:: sql

   CREATE TABLE courses (
     course_id int PRIMARY KEY,
     course_name varchar(80) NOT NULL
   );

   CREATE TABLE students (
     student_id int PRIMARY KEY,
     name varchar(80) NOT NULL,
     course_id int NOT NULL,
     FOREIGN KEY (course_id) REFERENCES courses(course_id)
   );

If students can enroll in several courses and each course can contain several
students, move course membership from ``students.course_id`` into an enrollment
table. A comma-separated list of course IDs cannot enforce a foreign key per
membership and makes exact matching and joins harder. The composite primary key
below allows one row per student/course pair:

.. code-block:: sql

   CREATE TABLE enrollments (
     student_id int NOT NULL,
     course_id int NOT NULL,
     PRIMARY KEY (student_id, course_id),
     FOREIGN KEY (student_id) REFERENCES students(student_id),
     FOREIGN KEY (course_id) REFERENCES courses(course_id)
   );

Keep relationship attributes such as ``enrolled_at`` or ``grade`` in
``enrollments``. If the same student can take the same course again, identify
the specific offering or attempt in the key. When course rosters are a frequent
lookup, a reverse index puts ``course_id`` first:

.. code-block:: sql

   CREATE INDEX enrollments_course_student_idx
     ON enrollments (course_id, student_id);

Production Modeling Deep Dive: Bidirectional Social Follower Graphs
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In consumer social applications (such as Twitter/X, Instagram, or GitHub), users
can follow other users. This is a **self-referencing Many-to-Many (M:N)** relationship
on the ``users`` entity.

To implement this efficiently at scale:

1. Create a dedicated junction table with a composite primary key:

.. code-block:: sql

   CREATE TABLE follows (
     follower_id int NOT NULL,
     followee_id int NOT NULL,
     created_at datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
     PRIMARY KEY (follower_id, followee_id),
     FOREIGN KEY (follower_id) REFERENCES users(id) ON DELETE CASCADE,
     FOREIGN KEY (followee_id) REFERENCES users(id) ON DELETE CASCADE
   );

2. **The Bidirectional Query Challenge**:

   * The clustered primary key on ``(follower_id, followee_id)`` instantly resolves
     *"Who is User A following?"* using a fast index range scan on ``follower_id``.
   * However, querying *"Who are User A's followers?"* filters on ``followee_id``.
     Because ``followee_id`` is the second column of the composite key, standard B-Tree
     left-prefix rules prevent the engine from using the primary key index, forcing
     an expensive full table scan.
   * **The Solution**: Create a secondary reverse index on ``(followee_id, follower_id)``:

.. code-block:: sql

   CREATE INDEX idx_follows_reverse
   ON follows (followee_id, follower_id);

With both indexes in place, both directions of the social graph resolve as sub-millisecond,
index-only scans.

Unique Constraint
~~~~~~~~~~~~~~~~~

A unique constraint prevents two rows from storing identical values for the
specified column or column group, while permitting ``NULL`` values (in most SQL dialects):

.. code:: sql

   CREATE TABLE Users (
     id int NOT NULL AUTO_INCREMENT,
     email varchar(255) NOT NULL,
     PRIMARY KEY (id),
     UNIQUE (email)
   );

NOT NULL Constraint
~~~~~~~~~~~~~~~~~~~

The ``NOT NULL`` constraint guarantees that a column cannot store ``NULL`` (missing
or unknown) values, enforcing that valid data must be supplied for every insert:

.. code:: sql

   CREATE TABLE Employees (
     id int NOT NULL AUTO_INCREMENT,
     first_name varchar(50) NOT NULL,
     last_name varchar(50) NOT NULL,
     hire_date date NOT NULL,
     PRIMARY KEY (id)
   );

CHECK Constraint
~~~~~~~~~~~~~~~~

A ``CHECK`` constraint validates that all values inserted or updated in a column
satisfy a custom boolean logical condition:

.. code:: sql

   CREATE TABLE Accounts (
     id int NOT NULL AUTO_INCREMENT,
     account_number varchar(20) NOT NULL,
     balance decimal(12, 2) NOT NULL,
     status varchar(20) NOT NULL DEFAULT 'active',
     PRIMARY KEY (id),
     CONSTRAINT chk_positive_balance CHECK (balance >= 0.00),
     CONSTRAINT chk_valid_status CHECK (status IN ('active', 'suspended', 'closed'))
   );

Use database constraints for invariants shared by every writer, including
the API, imports, and background jobs. Application validation can explain
input errors early. The database still enforces the rule during the write.
For a required positive quantity, combine ``NOT NULL`` and
``CHECK (quantity > 0)``. In PostgreSQL, a ``CHECK`` passes when its
expression is true or unknown, so ``NOT NULL`` rejects a missing quantity.
Mark a column nullable only when its absence has a defined meaning.

.. _sql-schema-design-workflow:

Relational Schema Design Workflow
---------------------------------

Start by writing down what one row represents in each table and which
business rules must hold during every write. The examples in this workflow
use PostgreSQL. Review the resulting design in this order:

1. Map entities and :ref:`relationship cardinalities <sql-er-mapping>`.
   Use a junction table when both sides can have many related rows.
2. Choose :ref:`stable row identifiers <sql-row-identity>` and enforce
   any business keys independently.
3. :ref:`Normalize the schema <sql-normalization>` so each current fact has
   one authoritative location. Identify which historical values must be
   captured when a transaction occurs.
4. Choose :ref:`data types <sql-common-data-types>` and encode shared
   invariants with :ref:`database constraints <sql-keys-and-constraints>`.
5. Apply :ref:`consistent names <sql-schema-naming>`, record relevant
   :ref:`lifecycle timestamps <sql-row-timestamps>`, and distinguish typed
   columns from :ref:`flexible attributes <sql-jsonb-attributes>`.
6. Run representative inserts, updates, joins, and deletes. Verify that an
   invalid quantity, a duplicate business key, and a missing foreign-key
   target each fail as expected. Check common query plans on representative
   data before adding indexes.

.. _sql-schema-naming:

Consistent Schema Naming
~~~~~~~~~~~~~~~~~~~~~~~~

Choose one convention and apply it across DDL, migrations, and queries.
In PostgreSQL, unquoted lowercase ``snake_case`` identifiers avoid the need
to quote mixed-case names. A practical convention is plural table names
(``users``, ``orders``), ``id`` for entity primary keys, and a singular
reference name plus ``_id`` for foreign keys (``orders.user_id``). When two
columns reference the same table, name them for their roles, as in
``sender_id`` and ``recipient_id``. Use ``_at`` for instants such as
``paid_at`` and descriptive names for calendar dates such as ``billing_date``.

.. _sql-row-timestamps:

Row Lifecycle Timestamps
~~~~~~~~~~~~~~~~~~~~~~~~

Add ``created_at`` when the time a row first entered the database is useful.
Add ``updated_at`` for mutable rows when readers need the latest write time.
Use domain timestamps such as ``refunded_at`` when the business event can
occur before the row is recorded. Add ``deleted_at`` only for a deliberate
soft-delete workflow and account for it in normal reads and uniqueness rules.

.. figure:: assets/sql-row-lifecycle-timestamps.svg
   :alt: At insert, defaults set created_at and updated_at to t0. Two later updates keep created_at at t0 and set updated_at to t1, then t2, losing the intermediate value from the row.
   :align: center
   :width: 100%
   :class: topic-infographic

   Creation time stays fixed while each update replaces the previous timestamp. Store separate events to retain intermediate changes.

PostgreSQL evaluates ``DEFAULT now()`` when the column is omitted on insert.
``now()`` returns the start of the current transaction. To maintain
``updated_at`` across direct SQL and application writes, use a row trigger.
This example records the start time of each update statement, including
statements that write the same values again. It records statement time
before commit:

.. code-block:: postgresql

   CREATE TABLE support_tickets (
     id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
     subject text NOT NULL,
     created_at timestamptz NOT NULL DEFAULT now(),
     updated_at timestamptz NOT NULL DEFAULT now()
   );

   CREATE FUNCTION stamp_ticket_update() RETURNS trigger
   LANGUAGE plpgsql AS $$
   BEGIN
     NEW.updated_at := statement_timestamp();
     RETURN NEW;
   END;
   $$;

   CREATE TRIGGER support_tickets_stamp_update
   BEFORE UPDATE ON support_tickets
   FOR EACH ROW EXECUTE FUNCTION stamp_ticket_update();

Insert a ticket, update its subject in a later statement, and compare both
columns with ``RETURNING created_at, updated_at``. For an audit trail, write
append-only events with the actor, time, and change details.

.. _sql-jsonb-attributes:

Typed Columns and PostgreSQL JSONB
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Keep stable fields that drive joins, required business rules, or reporting in
typed columns. Use ``jsonb`` for attributes that vary by record, optional
settings, or parsed event details. PostgreSQL validates JSON syntax. Add
checks or application validation for the shape your domain expects. A
foreign-key constraint operates on columns, so store a reference such as
``category_id`` in a column where PostgreSQL can enforce it.

.. figure:: assets/sql-jsonb-query-paths.svg
   :alt: A products row has typed id and name columns plus JSONB attributes. A GIN index supports containment, and a B-tree expression index supports color equality.
   :align: center
   :width: 100%
   :class: topic-infographic

   The JSONB query operator determines which index can support the lookup.

.. code-block:: sql

   CREATE TABLE products (
     id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
     name text NOT NULL,
     attributes jsonb NOT NULL DEFAULT '{}'::jsonb,
     CONSTRAINT products_attributes_object
       CHECK (jsonb_typeof(attributes) = 'object')
   );

   -- For containment queries across variable attributes.
   CREATE INDEX products_attributes_gin_idx
     ON products USING gin (attributes);

   SELECT id FROM products WHERE attributes @> '{"color":"blue"}';

   -- For equality on one frequently queried text attribute.
   CREATE INDEX products_color_idx
     ON products ((attributes ->> 'color'));

   SELECT id FROM products WHERE attributes ->> 'color' = 'blue';

Add the index that fits the workload and use ``EXPLAIN`` to check the plan.
Promote an attribute to a typed column when it becomes a stable part of the
model and needs uniform validation. If a webhook signature or replay workflow
requires the exact incoming bytes, retain those bytes separately. ``jsonb``
normalizes details such as whitespace and object key order.

.. _sql-table-commands:

Common Commands
---------------

The following examples use common MySQL/MariaDB syntax. Other databases may
use different commands for listing databases and tables.

.. code:: sql

   CREATE DATABASE app_db;
   USE app_db;
   SHOW DATABASES;
   SHOW TABLES;

Table Definitions and Cleanup
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Data Definition Language (DDL) includes statements that create, change, or
remove database objects. MySQL also classifies ``TRUNCATE TABLE`` as DDL.

.. figure:: assets/sql-table-command-effects.svg
   :alt: CREATE TABLE adds an empty table, ALTER TABLE changes its definition, TRUNCATE TABLE empties it, and DROP TABLE removes it. DELETE with WHERE removes matching rows and keeps the table.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose a table command by the effect you want on the definition and the rows.

In a scratch database, create a table and add a nullable column. Continue
with the CRUD examples below to populate it.

.. code:: sql

   CREATE TABLE products (
     id int NOT NULL AUTO_INCREMENT,
     name varchar(120) NOT NULL,
     price decimal(10, 2) NOT NULL,
     in_stock boolean NOT NULL DEFAULT true,
     created_at datetime NOT NULL,
     PRIMARY KEY (id)
   );

   ALTER TABLE products ADD COLUMN sku varchar(40);

After practicing with the sample rows, choose a cleanup command to run against
the scratch table.

.. code-block:: sql

   -- Empty the table so it can be used again.
   TRUNCATE TABLE products;

   -- Remove the table and its data.
   DROP TABLE products;

MySQL issues an implicit commit for the table DDL shown above.
``TRUNCATE TABLE`` resets the ``AUTO_INCREMENT`` counter, skips
``ON DELETE`` triggers, and can fail if another table has a foreign key
referencing it. In PostgreSQL, ``TRUNCATE`` can be rolled back within
a transaction and preserves owned sequence values by default.

CRUD Operations
---------------

Data Manipulation Language (DML) includes ``INSERT``, ``UPDATE``, and
``DELETE``. A plain ``SELECT`` reads a result set without changing the
stored rows. Some references call the read category Data Query Language (DQL).

.. code:: sql

   INSERT INTO products (id, name, price, created_at)
   VALUES (1, 'Keyboard', 49.99, '2026-08-09 10:00:00');

   SELECT id, name, price
   FROM products
   WHERE in_stock = true;

   UPDATE products
   SET price = 44.99
   WHERE id = 1;

   DELETE FROM products
   WHERE id = 1;

``UPDATE`` and ``DELETE`` affect every row when the ``WHERE`` clause is
omitted. Preview the target rows with a ``SELECT`` using the same predicate,
then check the affected row count inside a :ref:`transaction <sql-transaction>`.

.. _sql-select-clauses:

SELECT Clauses and Predicates
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Syntax
     - Purpose
   * - ``SELECT``, ``FROM``, ``AS``
     - Choose output expressions and sources. ``AS`` gives a column or
       table an alias within the statement.
   * - ``WHERE``, ``AND``, ``OR``
     - Keep rows whose condition is true. Use parentheses to make
       combinations with ``AND`` and ``OR`` explicit.
   * - ``IN``, ``LIKE``, ``IS NULL``
     - Match a list of values, match a text pattern, or check for a
       missing value. In ``LIKE``, ``%`` matches any sequence of characters
       and ``_`` matches one character.
   * - ``GROUP BY``, ``HAVING``
     - :ref:`Summarize rows by group and filter the summaries <sql-aggregation>`.
   * - ``DISTINCT``
     - Return one copy of each unique combination of selected values.
   * - ``ORDER BY``, ``LIMIT``, ``OFFSET``
     - :ref:`Sort results and return a slice <sql-result-pagination>`.
       ``ASC`` is the default direction, and ``DESC`` reverses it.

See :ref:`sql-practical-queries` for examples of numeric filters, pattern
matching, and deduplication.

After inserting the sample product, use this query to find in-stock
products whose SKU is still missing.

.. code-block:: sql

   SELECT p.name AS product_name
   FROM products AS p
   WHERE p.in_stock = true AND p.sku IS NULL;

.. _sql-join-types:

Joins and Aggregation
---------------------

SQL joins combine rows across related tables. A join with an ``ON`` condition
produces one output row per matching pair. For example, if two students have
the same department ID, the department appears in both output rows.

.. figure:: assets/sql-joins-set-operations.svg
   :alt: Ada and Ben both match CSE and appear in all four joins. LEFT JOIN also returns unmatched students Bob and Cy. RIGHT JOIN also returns the unmatched department Bio. FULL OUTER JOIN includes all five rows, and CROSS JOIN makes eight pairs.
   :align: center
   :width: 100%
   :class: topic-infographic

   Matching pairs can share a department. Outer joins add rows with NULL on the missing side.

.. list-table:: Relational Join Types and Use Cases
   :header-rows: 1
   :widths: 22 44 34

   * - Join Type
     - Matching Semantics
     - Example Use Case
   * - ``INNER JOIN``
     - Returns one row for each pair whose join condition is true.
     - Active customers who have at least one saved phone number.
   * - ``LEFT JOIN`` (``LEFT OUTER JOIN``)
     - Keeps all rows from the left table, filling ``NULL`` for missing right-table columns.
     - All students paired with their department, including unassigned students.
   * - ``RIGHT JOIN`` (``RIGHT OUTER JOIN``)
     - Keeps all rows from the right table, filling ``NULL`` for missing left-table columns.
     - Every department paired with students, including empty departments.
   * - ``FULL OUTER JOIN``
     - Returns all matching pairs and adds each unmatched row from either side, filling missing columns with ``NULL``.
     - Reconciling invoices against payments to spot mismatches on either side.
   * - ``CROSS JOIN``
     - Cartesian product combining every left row with every right row.
     - Generating all size-and-color SKU matrix combinations.

Join related tables through their keys:

.. code:: sql

   SELECT c.name, p.number, p.type
   FROM Customers AS c
   INNER JOIN PhoneNumbers AS p
     ON p.customer_id = c.id;

For a ``LEFT JOIN``, put right-table criteria in ``ON`` when the left side must
retain rows without a qualifying match. Moving a condition
such as ``p.type = 'mobile'`` to ``WHERE`` removes customers without a matching
mobile phone because the condition evaluates to unknown for a null-extended row.
PostgreSQL supports ``FULL OUTER JOIN`` directly. MySQL 8.4 has no native
``FULL OUTER JOIN`` syntax.

Subqueries
~~~~~~~~~~

A **subquery** (nested query) places a ``SELECT`` statement inside another
``SELECT``, ``INSERT``, ``UPDATE``, or ``DELETE`` statement—commonly inside
``WHERE ... IN (...)``, ``EXISTS (...)``, or a ``FROM`` derived table:

.. code:: sql

   -- Return students belonging to the CSE department using a subquery
   SELECT name
   FROM Students
   WHERE dept_id IN (
     SELECT id
     FROM Departments
     WHERE dept_name = 'CSE'
   );

For complex analytical pipelines that chain multiple intermediate sets, prefer
**Common Table Expressions (CTEs)** with ``WITH ... AS (...)`` or indexed joins
for readability and query planner clarity.

Aggregate rows by group:

.. code:: sql

   SELECT customer_id, COUNT(*) AS phone_count
   FROM PhoneNumbers
   GROUP BY customer_id;

.. _sql-query-execution-order:

SQL Query Execution Order
-------------------------

Read a basic ``SELECT`` statement in logical processing order to see
which rows, groups, and aliases are available at each stage.

1. ``FROM`` chooses the sources. Each qualified ``JOIN`` can evaluate an
   ``ON`` condition while pairing rows. Outer joins add unmatched rows.
2. ``WHERE`` filters the resulting individual rows.
3. ``GROUP BY`` groups the remaining rows and aggregates are calculated.
4. ``HAVING`` filters the groups.
5. ``SELECT`` computes the output columns.
6. ``DISTINCT`` removes duplicate output rows when requested.
7. ``ORDER BY`` sorts the result.
8. ``OFFSET`` skips rows, and ``LIMIT`` caps the number returned after the skip.

.. figure:: assets/sql-logical-query-order.svg
   :alt: Follow the logical order from FROM and JOIN with ON to WHERE, GROUP BY and HAVING, SELECT and DISTINCT, then ORDER BY, OFFSET, and LIMIT.
   :align: center
   :width: 100%
   :class: topic-infographic

   Logical processing explains the result. The optimizer chooses the physical execution plan.

.. code:: sql

   SELECT department, COUNT(*) AS employee_count
   FROM employees
   WHERE salary > 50000
   GROUP BY department
   HAVING COUNT(*) > 5
   ORDER BY employee_count DESC, department ASC
   LIMIT 10;

``ORDER BY`` can use the output alias ``employee_count``. In ``WHERE``,
use source columns such as ``salary``. The count is available when
``HAVING`` runs, so use ``HAVING COUNT(*) > 5`` to filter groups.

The Physical Query Execution Pipeline and Optimizer Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/sql-query-execution-engine-pipeline.svg
   :alt: The 4-stage query execution pipeline from SQL parsing to execution, join algorithms, and optimizer statistics troubleshooting.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database engines parse, rewrite, cost-optimize, and execute queries using Volcano iterators and specialized physical join algorithms.

While logical query order governs the semantic scoping of SQL clauses, the physical
execution of a query follows a rigorous four-stage database engine pipeline:

1. **Parser**:

   * Lexical analysis tokenizes the raw SQL string.
   * Syntactic analysis validates SQL grammar and constructs an **Abstract Syntax Tree (AST)**.
2. **Rewriter / Preprocessor**:

   * Resolves table and column names against catalog metadata (data dictionaries).
   * Expands views into their underlying query expressions.
   * Applies rule-based static optimizations (such as constant folding, e.g., replacing ``WHERE 1 = 1``,
     or flattening trivial subqueries).
3. **Cost-Based Optimizer (CBO)**:

   * Generates candidate physical execution trees (join order permutations, scan algorithms, index choices).
   * Leverages database **catalog statistics** (histograms, row counts, page counts, NULL fractions)
     to estimate CPU and disk I/O costs for each candidate.
   * Selects the lowest estimated-cost execution plan.
4. **Execution Engine**:

   * Translates the chosen physical plan into an execution tree of operator nodes.
   * Uses the **Volcano Iterator Model** (pipelined streaming via ``open()``, ``next()``, and ``close()``
     methods), allowing rows to flow between operators in memory without buffering entire intermediate
     result sets on disk whenever possible.

Physical Join Algorithms
^^^^^^^^^^^^^^^^^^^^^^^^

When combining data across multiple relations, the query optimizer selects one of
three primary physical join algorithms based on data volume, sorting, and index availability:

.. list-table:: Physical Join Strategies
   :header-rows: 1
   :widths: 20 40 40

   * - Join Algorithm
     - Optimal Scenario
     - Execution Characteristics
   * - **Nested Loop Join**
     - Small outer dataset; index available on the inner join key.
     - Iterates through outer rows one by one, performing an index probe into the inner table.
       Very fast for small result sets (e.g., ``LIMIT 10``) or highly selective filters.
   * - **Hash Join**
     - Large unsorted inputs; equality join predicates (``A.id = B.id``).
     - **Build Phase**: Scans the smaller input and constructs an in-memory hash table on the join key.
       **Probe Phase**: Streams the larger input, probing the hash table for matching rows.
       Requires memory buffer allocation (e.g., ``work_mem``).
   * - **Sort-Merge Join**
     - Inputs are already pre-sorted (via index scan), or non-equality range joins (``A.val BETWEEN B.low AND B.high``).
     - Both input relations are sorted on the join key, and a two-pointer cursor merges rows linearly.
       Extremely efficient if inputs are already sorted by clustered indexes.

Plan Inspection and Verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Engineers verify how the optimizer plans and executes a query using ``EXPLAIN``:

.. code-block:: sql

   -- Inspect estimated optimizer plan without running the query
   EXPLAIN
   SELECT e.name, d.department_name
   FROM employees e
   JOIN departments d ON e.department_id = d.id
   WHERE e.salary > 80000;

   -- Execute the query and compare estimated costs with ACTUAL execution rows and time
   EXPLAIN ANALYZE
   SELECT e.name, d.department_name
   FROM employees e
   JOIN departments d ON e.department_id = d.id
   WHERE e.salary > 80000;

Performance Troubleshooting: Stale Statistics Regression
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A query that executes in 2 milliseconds can abruptly regress to 30 seconds as production
data grows. The most common root cause is **stale optimizer statistics**:

* **Failure Mode**: After massive batch inserts, bulk deletions, or schema imports,
  catalog histograms become outdated. The optimizer underestimates table volume (e.g.,
  estimating 10 rows instead of 2,000,000 rows). Based on this false estimate, it selects
  a **Nested Loop Join** instead of a **Hash Join**, creating billions of random disk seeks.
* **Resolution**: Run the catalog analysis command to recalculate histograms and row distributions:
  * PostgreSQL: ``ANALYZE employees;`` (or ``VACUUM ANALYZE employees;``)
  * MySQL: ``ANALYZE TABLE employees;``
  * Verify with ``EXPLAIN ANALYZE`` that the estimated row count matches the actual row count within an order of magnitude.

The Physical Query Execution Pipeline and Optimizer Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/sql-query-execution-engine-pipeline.svg
   :alt: The 4-stage query execution pipeline from SQL parsing to execution, join algorithms, and optimizer statistics troubleshooting.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database engines parse, rewrite, cost-optimize, and execute queries using Volcano iterators and specialized physical join algorithms.

While logical query order governs the semantic scoping of SQL clauses, the physical
execution of a query follows a rigorous four-stage database engine pipeline:

1. **Parser**:

   * Lexical analysis tokenizes the raw SQL string.
   * Syntactic analysis validates SQL grammar and constructs an **Abstract Syntax Tree (AST)**.

2. **Rewriter / Preprocessor**:

   * Resolves table and column names against catalog metadata (data dictionaries).
   * Expands views into their underlying query expressions.
   * Applies rule-based static optimizations (such as constant folding, e.g., replacing ``WHERE 1 = 1``,
     or flattening trivial subqueries).

3. **Cost-Based Optimizer (CBO)**:

   * Generates candidate physical execution trees (join order permutations, scan algorithms, index choices).
   * Leverages database **catalog statistics** (histograms, row counts, page counts, NULL fractions)
     to estimate CPU and disk I/O costs for each candidate.
   * Selects the lowest estimated-cost execution plan.

4. **Execution Engine**:

   * Translates the chosen physical plan into an execution tree of operator nodes.
   * Uses the **Volcano Iterator Model** (pipelined streaming via ``open()``, ``next()``, and ``close()``
     methods), allowing rows to flow between operators in memory without buffering entire intermediate
     result sets on disk whenever possible.

Physical Join Algorithms
^^^^^^^^^^^^^^^^^^^^^^^^

When combining data across multiple relations, the query optimizer selects one of
three primary physical join algorithms based on data volume, sorting, and index availability:

.. list-table:: Physical Join Strategies
   :header-rows: 1
   :widths: 20 40 40

   * - Join Algorithm
     - Optimal Scenario
     - Execution Characteristics
   * - **Nested Loop Join**
     - Small outer dataset; index available on the inner join key.
     - Iterates through outer rows one by one, performing an index probe into the inner table.
       Very fast for small result sets (e.g., ``LIMIT 10``) or highly selective filters.
   * - **Hash Join**
     - Large unsorted inputs; equality join predicates (``A.id = B.id``).
     - **Build Phase**: Scans the smaller input and constructs an in-memory hash table on the join key.
       **Probe Phase**: Streams the larger input, probing the hash table for matching rows.
       Requires memory buffer allocation (e.g., ``work_mem``).
   * - **Sort-Merge Join**
     - Inputs are already pre-sorted (via index scan), or non-equality range joins (``A.val BETWEEN B.low AND B.high``).
     - Both input relations are sorted on the join key, and a two-pointer cursor merges rows linearly.
       Extremely efficient if inputs are already sorted by clustered indexes.

Plan Inspection and Verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Engineers verify how the optimizer plans and executes a query using ``EXPLAIN``:

.. code-block:: sql

   -- Inspect estimated optimizer plan without running the query
   EXPLAIN
   SELECT e.name, d.department_name
   FROM employees e
   JOIN departments d ON e.department_id = d.id
   WHERE e.salary > 80000;

   -- Execute the query and compare estimated costs with ACTUAL execution rows and time
   EXPLAIN ANALYZE
   SELECT e.name, d.department_name
   FROM employees e
   JOIN departments d ON e.department_id = d.id
   WHERE e.salary > 80000;

Performance Troubleshooting: Stale Statistics Regression
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A query that executes in 2 milliseconds can abruptly regress to 30 seconds as production
data grows. The most common root cause is **stale optimizer statistics**:

* **Failure Mode**: After massive batch inserts, bulk deletions, or schema imports,
  catalog histograms become outdated. The optimizer underestimates table volume (e.g.,
  estimating 10 rows instead of 2,000,000 rows). Based on this false estimate, it selects
  a **Nested Loop Join** instead of a **Hash Join**, creating billions of random disk seeks.
* **Resolution**: Run the catalog analysis command to recalculate histograms and row distributions:
  * PostgreSQL: ``ANALYZE employees;`` (or ``VACUUM ANALYZE employees;``)
  * MySQL: ``ANALYZE TABLE employees;``
  * Verify with ``EXPLAIN ANALYZE`` that the estimated row count matches the actual row count within an order of magnitude.

Advanced Query Patterns
-----------------------

These examples assume tables such as ``employees``, ``departments``, and
``orders``. Common table expressions and window functions require a database
version that supports them, such as MySQL 8.0 or newer. Add a stable tie-breaker
to window ordering whenever repeatable results matter.

Find Duplicate Values
~~~~~~~~~~~~~~~~~~~~~

Group by the candidate key and keep only repeated values:

.. code-block:: sql

   SELECT email, COUNT(*) AS occurrence_count
   FROM employees
   GROUP BY email
   HAVING COUNT(*) > 1;

Decide how ``NULL`` should be treated before using this to clean data. Prevent
future duplicates with a unique constraint when the business rule requires
one value per row.

Compare a Row with Its Group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A correlated subquery can compare each employee with the average for that
employee's department:

.. code-block:: sql

   SELECT e.id, e.name, e.department_id, e.salary
   FROM employees AS e
   WHERE e.salary > (
     SELECT AVG(peer.salary)
     FROM employees AS peer
     WHERE peer.department_id = e.department_id
   );

Find Rows without a Related Record
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``NOT EXISTS`` for an anti-join. This example finds departments with no
employees:

.. code-block:: sql

   SELECT d.id, d.name
   FROM departments AS d
   WHERE NOT EXISTS (
     SELECT 1
     FROM employees AS e
     WHERE e.department_id = d.id
   );

``NOT EXISTS`` avoids the surprising ``NULL`` behavior that can make ``NOT IN``
return no rows.

The same pattern finds customers with no sales or products that have never
been sold:

.. code-block:: sql

   SELECT c.customer_id, c.name
   FROM customers AS c
   WHERE NOT EXISTS (
     SELECT 1
     FROM sales AS s
     WHERE s.customer_id = c.customer_id
   );

   SELECT p.product_id, p.product_name
   FROM products AS p
   WHERE NOT EXISTS (
     SELECT 1
     FROM sales AS s
     WHERE s.product_id = p.product_id
   );

Return the Top Rows per Group
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Rank rows inside each department, then filter the ranked result:

.. code-block:: sql

   WITH ranked_employees AS (
     SELECT
       e.id,
       e.name,
       e.department_id,
       e.salary,
       ROW_NUMBER() OVER (
         PARTITION BY e.department_id
         ORDER BY e.salary DESC, e.id ASC
       ) AS salary_rank
     FROM employees AS e
   )
   SELECT id, name, department_id, salary
   FROM ranked_employees
   WHERE salary_rank <= 3
   ORDER BY department_id, salary_rank;

``ROW_NUMBER`` returns exactly three rows when a department has at least three
employees. Use ``RANK`` ordered only by salary to include ties at the third row, or
``DENSE_RANK`` ordered only by salary to select the top three distinct salaries.
Keeping ``id`` in the ranking order would break salary ties.

Calculate a Running Total
~~~~~~~~~~~~~~~~~~~~~~~~~

Aggregate orders by day first, then apply a window function to the daily
results:

.. code-block:: sql

   WITH daily_sales AS (
     SELECT DATE(created_at) AS order_date, SUM(total_amount) AS daily_total
     FROM orders
     GROUP BY DATE(created_at)
   )
   SELECT
     order_date,
     daily_total,
     SUM(daily_total) OVER (
       ORDER BY order_date
       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
     ) AS running_total
   FROM daily_sales
   ORDER BY order_date;

Calculate Month-over-Month Growth
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``LAG`` to read the previous month's total. ``NULLIF`` prevents division
by zero:

.. code-block:: sql

   WITH monthly_sales AS (
     SELECT
       DATE_FORMAT(created_at, '%Y-%m-01') AS month_start,
       SUM(total_amount) AS revenue
     FROM orders
     GROUP BY DATE_FORMAT(created_at, '%Y-%m-01')
   ),
   sales_with_previous AS (
     SELECT
       month_start,
       revenue,
       LAG(revenue) OVER (ORDER BY month_start) AS previous_revenue
     FROM monthly_sales
   )
   SELECT
     month_start,
     revenue,
     previous_revenue,
     ROUND(
       100 * (revenue - previous_revenue) / NULLIF(previous_revenue, 0),
       2
     ) AS growth_percent
   FROM sales_with_previous
   ORDER BY month_start;

The first month has no previous value, so its growth percentage is ``NULL``.

Find the Second-Highest Distinct Value
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This form ignores duplicate rows at the highest salary:

.. code-block:: sql

   SELECT MAX(salary) AS second_highest_salary
   FROM employees
   WHERE salary < (SELECT MAX(salary) FROM employees);

The result is ``NULL`` when no lower distinct salary exists.

For in-depth architectural coverage of analytic window function mechanics,
ranking functions (``ROW_NUMBER``, ``RANK``, ``DENSE_RANK``, ``NTILE``), value
navigation (``LAG``, ``LEAD``, ``FIRST_VALUE``, ``LAST_VALUE``), cumulative
sums, and window frame clauses:

* See the comprehensive canonical guide: :doc:`window_functions`.

The expanded query cookbook is organized by use case in
:ref:`Real-World SQL Query Patterns <sql-real-world-query-patterns>`.

.. _sql-real-world-query-patterns:

.. toctree::
   :maxdepth: 2
   :caption: Real-World SQL Query Patterns

   window_functions
   employee_queries
   sales_reporting
   data_quality

Verification
~~~~~~~~~~~~

- Build a small fixture containing duplicates, ties, ``NULL`` values, missing
  relationships, and empty groups.
- State whether ties should produce a fixed row count or include every tie.
- Include a unique column in window ``ORDER BY`` clauses for deterministic
  output.
- Run ``EXPLAIN`` and inspect scanned rows, join order, and index usage before
  applying a query to production data.

.. _sql-indexes:

Indexes
-------

An **index** is an auxiliary data structure, standardly a self-balancing **B+ Tree**,
that stores key values and storage pointers so the database engine can locate
matching rows without performing a costly sequential full-table scan.
Like an index in a textbook, it maps a search key to a physical disk page address.

.. figure:: assets/sql-bplus-tree-index-architecture.svg
   :alt: B+ Tree index architecture detailing root and internal routing nodes, doubly linked leaf nodes for range scans, clustered vs secondary layouts, and fan-out advantages over binary search trees.
   :align: center
   :width: 100%
   :class: topic-infographic

   A B+ Tree index provides high fan-out and shallow depth to minimize disk I/O, with doubly linked leaf nodes enabling sequential range scans.

B+ Tree Architecture and Disk I/O Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Most relational database storage engines (such as MySQL InnoDB, PostgreSQL btree,
and Oracle) standardize on the **B+ Tree** data structure:

* **Internal Routing Nodes**: The root and intermediate levels store search key
  boundaries and child page pointers. Crucially, internal nodes **do not store data rows**,
  allowing each 4KB–16KB disk page to hold hundreds to thousands of routing keys (a very
  high **fan-out**).
* **Leaf Nodes**: The bottom-most level of the tree. In a clustered index, the leaf
  pages store the actual data rows; in a secondary index, they store the search key and
  a row pointer (or primary key reference).
* **Doubly Linked Leaf Chain**: All leaf nodes are linked in a continuous bidirectional
  linked list. Once a query navigates down to the first matching key via $O(\log N)$
  internal routing, range queries (such as ``BETWEEN 30 AND 60`` or ``> 100``) simply
  traverse adjacent leaf pages horizontally with $O(1)$ sequential I/O, without
  backtracking up the tree hierarchy.

Why a B+ Tree and Not a Binary Search Tree?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In computer science, balanced binary search trees (such as AVL or Red-Black trees)
provide $O(\log_2 N)$ search complexity. However, they are disastrous for persistent
database storage:

1. **Low Fan-Out & Excessive Tree Depth**: A binary tree has a fan-out of only 2.
   Indexing 1,000,000,000 rows requires a tree depth of $\approx \log_2(10^9) \approx 30$
   levels. Because each node represents a separate memory allocation, traversing 30
   levels would require **30 separate random disk page reads**, causing severe I/O latency.
2. **High Fan-Out of B+ Trees**: A B+ Tree node is sized exactly to match an operating
   system disk page (typically 8KB or 16KB) and stores hundreds of keys per node
   (fan-out $F \approx 100$ to $1,000$). With a fan-out of 500, a B+ Tree can index:
   * Level 1 (Root): 500 keys
   * Level 2: 250,000 keys
   * Level 3: 125,000,000 keys
   * Level 4: 62,500,000,000 keys (62.5 billion rows!)
   Any row among tens of billions of records is reached in only **3 to 4 disk page reads**,
   most of which are permanently cached in the database buffer pool.

.. figure:: ../dsa/assets/database-btree-index-traversal.svg
   :alt: Diagram of a B-Tree database index lookup for WHERE id = 342. The root node compares boundaries, skips non-matching ranges, follows the matching range, and locates the row in a leaf page.
   :align: center
   :width: 100%
   :class: topic-infographic

   A B-Tree index narrows a lookup to the branches that can contain the target key.

.. code:: sql

   -- Create an index for lookups by customer name
   CREATE INDEX idx_customers_name
   ON Customers (name);

   -- The optimizer may use that index to find matching rows
   SELECT id, name
   FROM Customers
   WHERE name = 'Amit';

   -- Create a composite (multi-column) index on department and status
   CREATE INDEX idx_emp_dept_status
   ON employees (department_id, active);

Use ``EXPLAIN`` with representative data to inspect whether the optimizer
chooses the index for a query.

Index Types and Implementation Trade-offs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Clustered Index**:

   * The physical table rows are sorted and stored directly in the leaf pages of the index.
   * A table can have **only one** clustered index (typically on the Primary Key).
   * Range scans and primary key lookups avoid secondary pointer indirection.
2. **Non-Clustered (Secondary) Index**:

   * An auxiliary structure stored separately from the main table data.
   * Leaf pages contain the indexed columns and a **row locator** (such as the tuple ID
     in PostgreSQL or the clustered primary key in MySQL InnoDB).
   * If a query requests columns not present in the secondary index, the engine must
     perform a secondary lookup into the clustered table (a "bookmark lookup"), unless
     the index is a **covering index**.
3. **Hash Index**:

   * Computes a hash of the search key, providing constant-time $O(1)$ point lookups
     (``WHERE id = 42``).
   * **Limitations**: Incapable of range scans (``>``, ``<``, ``BETWEEN``), partial prefix
     matching, or sorted output (``ORDER BY``). Useful primarily for dedicated in-memory
     point-lookup caches.

Clustered vs. Non-Clustered Indexes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These terms describe storage behavior that varies by database engine. Where a
clustered layout is supported, table rows are organized around one index key;
a secondary index stores its own keys and engine-specific row locations. Check
the database's documentation for the exact layout and lookup behavior.

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - Clustered Index
     - Non-Clustered (Secondary) Index
   * - **Physical Storage**
     - In engines with clustered storage, the index's leaf level contains the table rows.
     - Stored separately from the table rows, with entries that locate matching rows.
   * - **Quantity per Table**
     - At most one clustered row organization where the engine supports it.
     - Multiple secondary indexes are possible; there is no fixed ideal count.
   * - **Leaf Node Content**
     - Contains table rows in engines that use this clustered layout.
     - Contains index keys and row-location data; some indexes also store included columns.
   * - **Lookup Overhead**
     - The matching row is reached through the clustered index structure.
     - May require a separate table lookup unless the index covers the query.

The Trade-off: Read Acceleration vs. Write Amplification
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Indexes can help queries that filter, join, or order by indexed columns when the
chosen plan benefits from them. They also impose operational costs:

* **Storage Overhead**: Every index consumes additional disk space and memory in
  the database buffer pool.
* **Write Penalty**: Inserts, deletes, and changes to indexed values require
  maintenance of the affected indexes. Extra indexes add work to write-heavy
  workloads.
* **No universal index rule**: Small tables or low-selectivity queries may be
  faster with a table scan. Decide from real query patterns and data, and
  confirm the plan with ``EXPLAIN`` instead of using a fixed row-count threshold.

.. _sql-views-and-stored-procedures:

Views and Stored Procedures
---------------------------

.. figure:: assets/sql-views-and-stored-procedures.svg
   :alt: Architecture comparison between SQL Views as virtual tables for query abstraction and Stored Procedures as precompiled server-side execution routines for business logic.
   :align: center
   :width: 100%
   :class: topic-infographic

   Views provide virtual table query abstraction; stored procedures encapsulate precompiled procedural business logic.

Views
~~~~~

A **View** is a virtual table defined by an underlying SQL ``SELECT`` query.
Unlike a physical base table, a standard view does not store data rows on disk;
it stores only the SQL query definition in the database data dictionary. When an
application queries a view, the database engine executes the underlying query
dynamically (or merges the view definition with the outer query).

Advantages of Views:

* **Simplifies Complex Queries**: Encapsulates multi-table ``JOIN`` operations,
  subqueries, calculations, and aggregation into a single, clean virtual table
  name.
* **Improves Security & Data Masking**: Restricts direct user access to sensitive
  underlying columns or rows. For example, a view can expose employee names and
  departments while omitting salary, tax IDs, or password hashes.
* **Promotes Code Reusability**: Centralizes business reporting logic so
  multiple client applications, reporting dashboards, and developers query the
  exact same vetted definition.
* **Backward Compatibility**: If an underlying table schema changes (such as
  renaming or splitting columns), a view can preserve the original column
  interface to prevent breaking existing applications.

Creating and Querying a View:

.. code:: sql

   -- Create a view that restricts rows to active products
   CREATE VIEW active_products AS
   SELECT id, name, price, category_id
   FROM products
   WHERE in_stock = true AND status = 'active';

   -- Query the view exactly like a normal table
   SELECT name, price
   FROM active_products
   WHERE price < 50.00
   ORDER BY price ASC;

.. note::

   In PostgreSQL and other advanced RDBMS engines, a **Materialized View**
   physically caches query results on disk for high-performance reporting,
   requiring periodic ``REFRESH MATERIALIZED VIEW`` commands.

.. _sql-stored-procedures:

Stored Procedures
~~~~~~~~~~~~~~~~~

A **Stored Procedure** is a precompiled, named collection of one or more SQL
statements, procedural control logic (such as ``IF/ELSE`` branches and loops),
and variable declarations stored directly inside the database server.

Stored procedures can accept input parameters (``IN``), return output values
(``OUT`` or ``INOUT``), manage transaction boundaries (``START TRANSACTION``,
``COMMIT``, ``ROLLBACK``), and execute multi-statement business logic.

Advantages of Stored Procedures:

* **Faster Execution**: Stored procedures are parsed, validated, and optimized
  once upon creation. The compiled execution plan is cached in database memory,
  eliminating recurring query parsing overhead.
* **Reduced Network Traffic**: Complex multi-step operations run entirely on the
  database server. The client sends only a short invocation command
  (e.g., ``CALL process_order(101, 5)``) instead of transmitting hundreds of
  lines of procedural SQL queries back and forth across the network.
* **Better Security & SQL Injection Prevention**: Input arguments are strictly
  parameterized, mitigating SQL injection risks. Additionally, database
  administrators can grant users ``EXECUTE`` privilege on a procedure without
  granting direct ``SELECT``, ``INSERT``, or ``UPDATE`` permissions on the
  underlying tables.
* **Centralized Maintenance**: Business logic resides centrally in the
  database. If rules change (such as tax rate calculation), updating the stored
  procedure immediately updates all client applications without requiring
  application redeployments.

Creating and Calling a Stored Procedure:

.. code:: sql

   -- Example using MySQL syntax with input and output parameters
   DELIMITER //

   CREATE PROCEDURE ProcessProductSale (
       IN p_product_id INT,
       IN p_quantity INT,
       OUT p_total_price DECIMAL(10, 2)
   )
   BEGIN
       DECLARE v_unit_price DECIMAL(10, 2);
       DECLARE v_stock INT;

       -- Fetch current price and inventory
       SELECT price, stock INTO v_unit_price, v_stock
       FROM products
       WHERE id = p_product_id;

       -- Check inventory availability
       IF v_stock >= p_quantity THEN
           -- Deduct inventory
           UPDATE products
           SET stock = stock - p_quantity
           WHERE id = p_product_id;

           -- Calculate total
           SET p_total_price = v_unit_price * p_quantity;
       ELSE
           SIGNAL SQLSTATE '45000'
               SET MESSAGE_TEXT = 'Insufficient product stock.';
       END IF;
   END //

   DELIMITER ;

Executing the Stored Procedure:

.. code:: sql

   -- Call the procedure from an application or SQL client
   CALL ProcessProductSale(105, 3, @final_price);

   -- Retrieve the returned output parameter
   SELECT @final_price AS TotalSaleAmount;

Views vs. Stored Procedures Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Characteristic
     - View
     - Stored Procedure
   * - **Core Concept**
     - Virtual table defined by a ``SELECT`` query
     - Precompiled routine executing multiple statements & logic
   * - **Data Storage**
     - Stores query definition (virtual; no data on disk)
     - Stores precompiled code and execution plan in DB
   * - **Parameters**
     - Does not accept input parameters (filtered via ``WHERE``)
     - Accepts ``IN``, ``OUT``, and ``INOUT`` parameters
   * - **Data Modification**
     - Primarily read-only; updates allowed only under strict constraints
     - Full DML support (``INSERT``, ``UPDATE``, ``DELETE``, transactions)
   * - **Invocation**
     - Queried in ``FROM`` clause (e.g. ``SELECT * FROM view_name``)
     - Invoked via ``CALL procedure_name(args)`` or ``EXEC``
   * - **Primary Benefit**
     - Query simplification & column/row security masking
     - Business logic encapsulation, reduced network load & security

.. _sql-common-table-expressions:

Common Table Expressions (CTEs)
-------------------------------

A **Common Table Expression (CTE)** is a named, temporary result set defined
within the execution scope of a single SQL statement (such as ``SELECT``,
``INSERT``, ``UPDATE``, or ``DELETE``). Standardized in SQL:1999 and initiated
using the ``WITH`` keyword, CTEs replace deeply nested subqueries with clean,
top-down, human-readable data pipelines.

Unlike Views, CTEs are **not** persisted in the database catalog; they exist
purely for the lifetime of that single query execution.

Non-Recursive CTE Example
~~~~~~~~~~~~~~~~~~~~~~~~~

Consider calculating the average employee salary per department, and then finding
all employees whose earnings exceed their department's average:

.. code:: sql

   -- Define the temporary CTE named DeptAverages
   WITH DeptAverages AS (
       SELECT
           department_id,
           AVG(salary) AS avg_department_salary
       FROM employees
       GROUP BY department_id
   )
   -- Query and join the CTE in the main statement
   SELECT
       e.id,
       e.name,
       e.department_id,
       e.salary,
       ROUND(d.avg_department_salary, 2) AS dept_avg_salary,
       ROUND(e.salary - d.avg_department_salary, 2) AS diff_from_avg
   FROM employees e
   JOIN DeptAverages d ON e.department_id = d.department_id
   WHERE e.salary > d.avg_department_salary
   ORDER BY diff_from_avg DESC;

Multiple CTEs can be chained sequentially using commas:

.. code:: sql

   WITH ActiveCustomers AS (
       SELECT id, name FROM customers WHERE status = 'active'
   ),
   CustomerOrders AS (
       SELECT customer_id, COUNT(*) AS order_count, SUM(total) AS total_spent
       FROM orders
       GROUP BY customer_id
   )
   SELECT
       c.name,
       COALESCE(o.order_count, 0) AS total_orders,
       COALESCE(o.total_spent, 0.00) AS total_spent
   FROM ActiveCustomers c
   LEFT JOIN CustomerOrders o ON c.id = o.customer_id;

Recursive CTE Example (Hierarchical Data)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **Recursive CTE** references itself, making it uniquely suited for hierarchical,
parent-child, or graph structures—such as corporate organizational charts,
folder filetrees, or bill-of-materials traversal.

A recursive CTE consists of:

1. **Anchor Member**: The base query producing the initial seed rows (e.g., top-level executives).
2. **UNION ALL**: Merges the anchor results with recursive generations.
3. **Recursive Member**: Joins the CTE back to the base table to produce subsequent levels.
4. **Termination Condition**: Implicitly stops when the recursive member returns zero rows.

.. code:: sql

   WITH RECURSIVE OrgChart AS (
       -- 1. Anchor member: Find the CEO (who has no manager)
       SELECT
           id,
           name,
           manager_id,
           1 AS hierarchy_level
       FROM employees
       WHERE manager_id IS NULL

       UNION ALL

       -- 2. Recursive member: Find subordinates of previously resolved levels
       SELECT
           e.id,
           e.name,
           e.manager_id,
           o.hierarchy_level + 1
       FROM employees e
       JOIN OrgChart o ON e.manager_id = o.id
   )
   SELECT
       hierarchy_level,
       name,
       manager_id
   FROM OrgChart
   ORDER BY hierarchy_level ASC, name ASC;

Query Optimization Checklist
----------------------------

- Select only the columns needed instead of using ``SELECT *``.
- Index columns used frequently in ``WHERE``, ``JOIN``, and ``ORDER BY``.
- Use ``EXPLAIN`` or the database's query-plan tool before guessing.
- Filter early and avoid functions on indexed columns when possible.
- Prefer joins or common table expressions over deeply nested subqueries when
  they make the query clearer and easier to optimize.
- Use ``EXISTS`` for existence checks against large subquery results.
- Avoid unnecessary ``DISTINCT``, ``ORDER BY``, and ``GROUP BY`` work.
- Use ``UNION ALL`` when duplicate removal is not required.
- Keep database statistics current.
- Break very complex reporting queries into smaller steps or materialized
  views when the database and workload justify it.

.. _sql-transaction:

Transactions and Concurrency Control
------------------------------------

A database transaction groups one or more SQL operations into a single logical
unit of work that either completely succeeds or leaves the database completely
unchanged. Transactions are governed by the four **ACID** guarantees (Atomicity,
Consistency, Isolation, and Durability) to ensure data reliability across multi-user
environments, system crashes, and concurrent workloads.

.. _sql-acid:

The ACID Guarantees
~~~~~~~~~~~~~~~~~~~

- **Atomicity**: All operations in a transaction succeed, or none are kept. Partial
  failures trigger automatic rollback via undo logs.
- **Consistency**: The transaction transitions the database strictly between valid
  states, preserving all schema constraints and domain invariants.
- **Isolation**: Controls visibility and interference between concurrent transactions,
  preventing race conditions like Dirty Reads, Non-Repeatable Reads, and Lost Updates.
- **Durability**: Once committed, modifications survive system crashes and power
  failures via non-volatile Write-Ahead Logging (WAL).

For in-depth architectural coverage, including the complete transaction lifecycle,
locking protocols (Shared vs. Exclusive, Two-Phase Locking), concurrency control
paradigms (Pessimistic, Optimistic OCC, and Multi-Version MVCC), ANSI SQL-92
isolation levels, two-session verification scripts, and production troubleshooting:

* See the comprehensive canonical guide: :doc:`transactions_and_concurrency`.

.. toctree::
   :maxdepth: 2
   :caption: Transactions and Concurrency Control

   transactions_and_concurrency

.. _sql-normalization:

Normalization and Anomaly Prevention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Normalization** is the systematic process of organizing relational database
schemas to minimize duplicate data redundancy, enforce logical dependencies, and
prevent data modification anomalies.

.. figure:: assets/sql-normalization-bcnf-progression.svg
   :alt: Visual roadmap of database normalization progression from 1NF through BCNF, illustrating functional dependency rules, table decomposition, and 3NF vs BCNF differences.
   :align: center
   :width: 100%
   :class: topic-infographic

   Database normalization progressively eliminates repeating groups, partial dependencies, and transitive dependencies up through Boyce-Codd Normal Form (BCNF).

The Three Data Modification Anomalies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Un-normalized schemas where multiple real-world entities are combined into a
single table suffer from three critical data anomalies:

1. **Insertion Anomaly**: You cannot record a new fact without simultaneously
   inventing or recording unrelated data. For example, if employee and department
   data are stored together in an ``EmployeeProjects`` table, you cannot create a
   new department unless an employee is assigned to it immediately.
2. **Update Anomaly**: Redundant data stored across multiple rows causes inconsistency
   if an update is performed on some rows but missed on others. For example, if a
   department manager's name is duplicated across 500 employee records, updating
   499 of them leaves the database in an inconsistent, contradictory state.
3. **Deletion Anomaly**: Deleting a record to remove one entity inadvertently
   destroys unrelated information. For example, if the last employee in a
   department leaves the company and their row is deleted, the department's
   record, budget, and existence are permanently lost.

The Progressive Normal Forms (1NF through BCNF)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 15 35 50

   * - Normal Form
     - Core Rule
     - Violation & Resolution Example
   * - **1NF (First Normal Form)**
     - Every column must contain **atomic (indivisible)** values; each row must have a unique identifier; no repeating column groups.
     - **Violation**: An ``orders`` table storing multiple phone numbers or comma-separated item IDs in a single cell: ``"101, 102, 103"``.
       **Resolution**: Split into discrete rows or a dedicated ``order_items`` child table where each row holds exactly one item.
   * - **2NF (Second Normal Form)**
     - Must be in **1NF**, and all non-key columns must depend on the **entire candidate key** (eliminates *partial dependencies*).
     - **Violation**: In a table with composite primary key ``(order_id, product_id)``, storing ``product_name`` (which depends only on ``product_id``).
       **Resolution**: Move ``product_name`` into an independent ``products`` table referenced by foreign key.
   * - **3NF (Third Normal Form)**
     - Must be in **2NF**, and no non-key column may depend on another non-key column (eliminates *transitive dependencies*).
     - **Violation**: In an ``orders`` table ``(order_id PK, customer_id, customer_city)``, ``customer_id -> customer_city`` is a transitive dependency between non-keys.
       **Resolution**: Decompose into ``customers(customer_id PK, customer_city)`` and ``orders(order_id PK, customer_id FK)``.
   * - **BCNF (Boyce-Codd Normal Form)**
     - Stronger form of **3NF**: for every non-trivial functional dependency ``X -> Y``, the determinant ``X`` must strictly be a *super key*.
     - **Violation**: A scheduling table ``(student, subject, instructor)`` where each ``instructor`` teaches only one ``subject``, so non-super key ``instructor`` determines ``subject``.
       **Resolution**: Split into ``(instructor, subject)`` and ``(student, instructor)`` relations.

Architectural Deep Dive: 3NF vs. Boyce-Codd Normal Form (BCNF)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Why do database architects distinguish between 3NF and BCNF?

* **The 3NF Loophole**: In formal relational theory, a relation is in 3NF if for
  every non-trivial functional dependency :math:`X \to Y`:
  1. Either :math:`X` is a super key, **OR**
  2. :math:`Y` is a **prime attribute** (a member of any candidate key).
  This second clause allows dependencies where the determinant :math:`X` is *not* a
  super key, provided the dependent attribute belongs to some candidate key. While this
  ensures dependency preservation, it can still harbor redundancy when tables contain
  multiple overlapping composite candidate keys.
* **BCNF Strictness**: BCNF completely removes condition (2). In BCNF, for *every*
  functional dependency :math:`X \to Y`, the determinant :math:`X` must be a super key,
  period.
* **Conclusion**: Every relation in BCNF is guaranteed to be in 3NF, but a relation in
  3NF may fail BCNF. BCNF guarantees complete redundancy elimination at the expense of
  occasionally requiring cross-table constraints to preserve all functional dependencies.

Current Facts and Historical Snapshots
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Keep a customer's current phone number in ``customers`` and have ``orders``
reference the customer. A join returns the current number for each order.
An order's receipt address or price at purchase describes a separate historical
fact. Capture those values on the order or its line items so later edits to the
customer or product leave past transactions accurate.

.. legacy-anchor:: when-to-denormalize

Denormalization Use Cases
^^^^^^^^^^^^^^^^^^^^^^^^^

While normalized schemas (3NF) are optimal for transactional OLTP systems where
fast, atomic writes are essential, **denormalization** is deliberately applied in
analytical (OLAP) databases, data warehouses, and reporting marts. Pre-joining
tables into star or snowflake schemas eliminates costly multi-table ``JOIN``
computations for read-heavy business intelligence dashboards.
If a measured read bottleneck warrants a duplicate of a current fact, document
its authoritative source, refresh mechanism, and acceptable staleness.

.. _sql-architecture-core-concepts:

.. legacy-anchor:: core-sql-interview-questions-and-answers-for-analysts-and-engineers

Core SQL Concept Reference
--------------------------

.. figure:: assets/sql-architecture-core-concepts.svg
   :alt: Architectural overview of core SQL concepts: Indexes, Constraints, Normalization, Views, and Common Table Expressions (CTEs).
   :align: center
   :width: 100%
   :class: topic-infographic

   Mastering the five architectural pillars of SQL: Constraints enforce integrity, Normalization eliminates anomalies, Indexes accelerate access, Views abstract queries, and CTEs structure execution.

This reference connects schema integrity, data organization, query performance,
and reusable query structure. Use the linked sections for detailed examples
and engine-specific trade-offs.

.. legacy-anchor:: what-is-an-index-in-sql

Indexing Benefits and Costs
~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Definition**:
  An **index** is an auxiliary lookup structure that can help the database find
  rows by indexed values without always examining the whole table. The optimizer
  decides whether the index fits the query and data; see :ref:`sql-indexes` for
  examples and trade-offs.
* **Real-World Analogy**:
  Like the alphabetical index at the back of a textbook: instead of reading all
  1,000 pages to find where "PostgreSQL" is mentioned, you check the index for the
  term and jump directly to page 342.
* **Performance Trade-offs**:
  Balance read benefits against storage and write costs. Clustered and
  secondary index layouts vary by database engine; see :ref:`sql-indexes` before
  describing a specific engine's behavior.

.. legacy-anchor:: what-are-constraints-in-sql

Schema Constraints
~~~~~~~~~~~~~~~~~~

* **Definition**:
  **Constraints** are declarative business rules enforced directly by the RDBMS
  engine at the schema level to guarantee the accuracy, validity, and
  integrity of the stored data.
* **The 5 Essential Constraints**:

  1. ``PRIMARY KEY``: Uniquely identifies each row; strictly forbids duplicates and ``NULL`` values.
  2. ``FOREIGN KEY``: Enforces referential integrity by linking a column to a primary key in another table.
  3. ``UNIQUE``: Ensures all values in a column are distinct, while permitting ``NULL`` values.
  4. ``NOT NULL``: Guarantees that a column cannot store missing or blank ``NULL`` entries.
  5. ``CHECK``: Validates that values satisfy a custom boolean condition (e.g. ``CHECK (salary > 0)``).

.. legacy-anchor:: what-is-normalization

Normalization Principles
~~~~~~~~~~~~~~~~~~~~~~~~

* **Definition**:
  **Normalization** is the design methodology of decomposing large, redundant
  tables into smaller, logically connected tables to minimize data duplication
  and prevent insertion, update, and deletion anomalies.
* **The Normal Forms Progression**:

  * **1NF**: Atomic single values per cell, unique row keys, no repeating groups.
  * **2NF**: In 1NF + no partial dependencies (all non-key columns depend on the entire primary key).
  * **3NF**: In 2NF + no transitive dependencies (no non-key column depends on another non-key column).
* **Summary Rule of Thumb**:
  *"Every non-key attribute must provide a fact about the key, the whole key, and nothing but the key, so help me Codd."*

.. legacy-anchor:: what-is-a-view-in-sql

Views and Query Abstraction
~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Definition**:
  A **View** is a virtual table defined by an underlying SQL ``SELECT`` statement.
  Unlike a physical table, a standard view stores only the query definition in the
  database catalog—it consumes no disk space for data rows. When queried, the
  database engine executes or merges the underlying query dynamically.
* **View Use Cases**:

  * **Query Simplification**: Encapsulates 5-table joins and calculations behind a clean name.
  * **Security & Column Masking**: Exposes employee names and departments while omitting salaries or social security numbers.
  * **Backward Compatibility**: Allows changing underlying schemas without breaking external client applications.

.. legacy-anchor:: what-is-a-cte-common-table-expression-in-sql

Common Table Expressions (CTEs)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Definition**:
  A **Common Table Expression (CTE)** is a named, temporary result set defined
  using the ``WITH`` clause that exists exclusively within the execution scope
  of a single SQL statement.
* **CTE Benefits Compared with Subqueries**:
  CTEs replace deeply nested subqueries with a clean, top-down, procedural-like
  reading flow. They can be referenced multiple times within the same statement,
  and recursive CTEs enable traversing hierarchical parent-child data (such as
  organizational charts).

Summary Architectural Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 20 20 20 20

   * - Mechanism
     - Storage on Disk
     - Scope & Lifetime
     - Reusability
     - Primary Use Case
   * - **View**
     - Virtual (definition only)
     - Persistent database object
     - Across all queries & sessions
     - Centralized business metrics & security masking.
   * - **CTE (WITH)**
     - Memory / temp spool
     - Single SQL statement
     - Within defining query only
     - Query readability, modular logic & recursion.
   * - **Temp Table**
     - Physical temp disk/RAM
     - Current session / connection
     - Across multiple queries in session
     - Multi-step ETL scripts & indexing intermediate data.
   * - **Materialized View**
     - Physical table on disk
     - Persistent (refreshed on schedule)
     - Across all queries & sessions
     - Heavy reporting aggregates over massive tables.

.. _sql-practical-queries:

.. legacy-anchor:: practical-sql-interview-coding-challenges-filtering-aggregation-and-ranking

SQL Filtering, Aggregation, and Ranking Examples
------------------------------------------------

.. figure:: assets/sql-query-patterns-cheatsheet.svg
   :alt: Visual cheatsheet of practical SQL query patterns covering WHERE predicates, LIKE wildcards, DISTINCT, GROUP BY aggregates, HAVING group filters, and Nth-highest subqueries.
   :align: center
   :width: 100%
   :class: topic-infographic

   Essential SQL query archetypes evaluated against the canonical employees table schema.

These examples use an ``employees`` table to demonstrate the logical query
processing pipeline: filtering individual rows, grouping records, calculating
aggregates, and ordering results.

The examples below evaluate queries against this standard schema:

.. code-block:: sql

   CREATE TABLE employees (
     id INT PRIMARY KEY AUTO_INCREMENT,
     name VARCHAR(100) NOT NULL,
     age INT NOT NULL,
     department VARCHAR(50) NOT NULL,
     salary DECIMAL(10, 2) NOT NULL
   );

1. Row Filtering and Range Predicates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``WHERE`` clause filters individual records before grouping or aggregation
takes place.

.. legacy-anchor:: question-11-find-employees-with-salary-greater-than-60-000

Employees with Salary Greater than 60,000
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Filter rows based on a strict numeric inequality threshold:

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE salary > 60000;

* **Optimization & Indexing**: An index on ``salary`` may support a range lookup
  when the predicate is selective and the optimizer chooses it. Confirm the
  actual plan with ``EXPLAIN``; see :ref:`sql-indexes`.
* **NULL Behavior**: Any row where ``salary`` is ``NULL`` evaluates to
  ``UNKNOWN`` and is excluded by the ``WHERE`` filter.

.. legacy-anchor:: question-12-find-employees-older-than-30

Employees Older than 30
^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE age > 30;

* **Boundary Condition**: "Older than 30" uses the strict comparison ``> 30``.
  Use ``>= 30`` for "30 or older".

.. legacy-anchor:: question-13-find-employees-in-hr-or-it-departments

Employees in HR or IT Departments
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the set-membership ``IN`` operator to match multiple candidate values:

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE department IN ('HR', 'IT');

* **IN vs. OR**: Writing ``WHERE department IN ('HR', 'IT')`` is semantically
  identical to ``WHERE department = 'HR' OR department = 'IT'``. The ``IN`` syntax
  is more readable, easier to parameterize, and allows the optimizer to construct
  an in-list index scan.

.. legacy-anchor:: question-14-find-employees-with-salary-between-40-000-and-70-000

Employees with Salary Between 40,000 and 70,000
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the ``BETWEEN`` operator for bounded numerical or temporal ranges:

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE salary BETWEEN 40000 AND 70000;

* **Inclusive Boundaries**: In SQL, ``BETWEEN a AND b`` is **inclusive** on both
  endpoints (equivalent to ``salary >= 40000 AND salary <= 70000``). If the
  requirement specifies strict inequality, use explicit operators:
  ``salary > 40000 AND salary < 70000``.

2. Pattern Matching and Deduplication
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use wildcards to match text patterns and ``DISTINCT`` to remove duplicate
values from the result set.

.. legacy-anchor:: question-15-find-employees-whose-name-starts-with-a

Employee Names Starting with 'A'
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the ``LIKE`` operator with a trailing wildcard (``%``):

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE name LIKE 'A%';

* **Index Use**: A trailing wildcard may let a B-Tree narrow a prefix search,
  depending on the database, collation, and index definition. Check the plan
  with ``EXPLAIN`` rather than assuming the index will be used.
* **Case Sensitivity**: In MySQL with default collations, ``LIKE`` is case-insensitive.
  In PostgreSQL, ``LIKE`` is case-sensitive; use ``ILIKE 'a%'`` or
  ``LOWER(name) LIKE 'a%'`` for case-insensitive matching.

.. legacy-anchor:: question-16-find-employees-whose-name-ends-with-n

Employee Names Ending with 'n'
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the ``LIKE`` operator with a leading wildcard:

.. code-block:: sql

   SELECT *
   FROM employees
   WHERE name LIKE '%n';

* **Index Limitation**: A standard B-Tree generally cannot seek directly to a
  prefix for a leading-wildcard pattern, so the optimizer may scan many rows.
  Other index methods, such as trigram indexes where supported, may help; check
  the database's options and inspect the plan.

.. legacy-anchor:: question-17-find-all-unique-departments

Unique Departments
^^^^^^^^^^^^^^^^^^

Eliminate duplicate entries from the projection:

.. code-block:: sql

   SELECT DISTINCT department
   FROM employees;

* **DISTINCT vs. GROUP BY**: ``SELECT DISTINCT department FROM employees;`` and
  ``SELECT department FROM employees GROUP BY department;`` produce the same
  result. Use ``DISTINCT`` when your intent is solely deduplicating output columns.
  Reserve ``GROUP BY`` for queries that calculate aggregate metrics per group.

.. _sql-aggregation:

3. Aggregation and Group Metrics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Grouping produces one summary row per distinct grouping key. ``COUNT(*)``
counts all input rows in each group, and ``COUNT(column)`` counts only
those with a non-NULL value in that column. ``SUM``, ``AVG``, ``MIN``, and
``MAX`` ignore NULL inputs and return NULL when there are no non-NULL
values. Without ``GROUP BY``, an aggregate query summarizes all input
rows as one group.

.. legacy-anchor:: question-10-find-the-average-salary-of-each-department

Average Salary by Department
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: sql

   SELECT department, AVG(salary) AS average_salary
   FROM employees
   GROUP BY department;

* **Rounding Output**: In financial reports, wrap the aggregate in ``ROUND(AVG(salary), 2)``.

.. legacy-anchor:: question-18-19-and-20-highest-lowest-and-total-salary-by-department

Highest, Lowest, and Total Salary by Department
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Combine multiple aggregate functions across department buckets in a single query:

.. code-block:: sql

   -- Highest salary in each department
   SELECT department, MAX(salary) AS highest_salary
   FROM employees
   GROUP BY department;

   -- Lowest salary in each department
   SELECT department, MIN(salary) AS lowest_salary
   FROM employees
   GROUP BY department;

   -- Total payroll paid by each department
   SELECT department, SUM(salary) AS total_payroll
   FROM employees
   GROUP BY department;

.. legacy-anchor:: question-21-find-departments-having-more-than-5-employees

Departments with More Than Five Employees
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Filter aggregated groups using the ``HAVING`` clause:

.. code-block:: sql

   SELECT department, COUNT(*) AS employee_count
   FROM employees
   GROUP BY department
   HAVING COUNT(*) > 5;

.. _sql-where-vs-having:

Row Filters and Group Filters
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``WHERE`` filters rows before aggregation. ``HAVING`` filters the groups
after aggregation. In the illustrative input below, salaries are shown in
thousands and some values are missing. The figure first keeps active staff,
then keeps departments with at least two active staff.

.. figure:: assets/sql-aggregation-row-and-group-filters.svg
   :alt: WHERE keeps two active Engineering rows with salaries of 60k and NULL, and one active Sales row with 50k. GROUP BY reports headcounts of two and one. HAVING keeps Engineering, whose average uses the one known salary.
   :align: center
   :width: 100%
   :class: topic-infographic

   COUNT(*) includes the row with the missing salary, and AVG(salary) skips it.

For a ``staff`` table with the columns shown in the figure, the query is

.. code-block:: sql

   SELECT department, COUNT(*) AS headcount, AVG(salary) AS average_salary
   FROM staff
   WHERE active = true
   GROUP BY department
   HAVING COUNT(*) >= 2;

See :ref:`sales-reporting-where-having` for a runnable example of combining
both filters in a report.

4. Ranking, Pagination, and Nth-Highest Values
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ordering, limits, and ranking functions to select rows by relative position.

.. _sql-result-pagination:

Stable Ordering and Pagination
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To retrieve the second page of a salary report in MySQL or PostgreSQL,
order salaries from highest to lowest and use the unique employee ID as a
tie-breaker. ``OFFSET 10`` skips the first ten rows and ``LIMIT 10``
returns up to ten more.

.. code-block:: sql

   SELECT id, name, salary
   FROM employees
   ORDER BY salary DESC, id ASC
   LIMIT 10 OFFSET 10;

This order is repeatable for the same data. Inserts, deletes, or changes
to the sort key between page requests can shift rows across page boundaries.
For large offsets, the database may also need to scan many rows it skips.

.. legacy-anchor:: question-22-find-the-top-3-highest-paid-employees

Top Three Highest-Paid Employees
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: sql

   SELECT *
   FROM employees
   ORDER BY salary DESC, id ASC
   LIMIT 3;

The query returns at most three employees. To include all employees in the
top three distinct salary ranks, use a window function.

.. code-block:: sql

   WITH ranked_employees AS (
     SELECT *,
            DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
     FROM employees
   )
   SELECT *
   FROM ranked_employees
   WHERE salary_rank <= 3;

.. legacy-anchor:: question-23-find-the-second-highest-salary

Second-Highest Salary
^^^^^^^^^^^^^^^^^^^^^

The following approaches retrieve the second-highest distinct salary and
illustrate how duplicates and missing results affect the output.

**Approach 1: Correlated Subquery with MAX (Classic)**

Filter out the maximum salary from the candidate set, then take the maximum of
the remainder:

.. code-block:: sql

   SELECT MAX(salary) AS second_highest_salary
   FROM employees
   WHERE salary < (SELECT MAX(salary) FROM employees);

* **Advantage**: If the table contains only one distinct salary, or is empty,
  ``MAX()`` safely returns ``NULL`` rather than an empty result set.

**Approach 2: LIMIT and OFFSET with DISTINCT**

.. code-block:: sql

   SELECT DISTINCT salary AS second_highest_salary
   FROM employees
   ORDER BY salary DESC
   LIMIT 1 OFFSET 1;

* **Trap to Avoid**: Forgetting ``DISTINCT`` will return the highest salary twice
  if two employees tie for first place.
* **Limitation**: If only one employee exists, this query returns no rows (empty
  result) instead of ``NULL``. To return ``NULL`` on empty, wrap the query in a
  scalar subquery:

.. code-block:: sql

   SELECT (
     SELECT DISTINCT salary
     FROM employees
     ORDER BY salary DESC
     LIMIT 1 OFFSET 1
   ) AS second_highest_salary;

**Approach 3: Modern Window Function (Scalable to Nth-Highest)**

When asked for the 2nd, 3rd, or Nth-highest salary, use ``DENSE_RANK()``:

.. code-block:: sql

   WITH ranked_salaries AS (
     SELECT salary,
            DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
     FROM employees
   )
   SELECT MAX(salary) AS second_highest_salary
   FROM ranked_salaries
   WHERE rnk = 2;

Related Topics
--------------

- :doc:`PostgreSQL Operations <../postgres/index>`:
  Database administration, physical storage, backups, and spatial extensions.
- :doc:`The Modern Data Analytics Stack <../data_analytics/index>`:
  End-to-end data pipelines, cloud warehouses, dbt SQL transformations, and Airflow orchestration.

References
----------

- `PostgreSQL tutorial: relational concepts and SQL
  <https://www.postgresql.org/docs/current/tutorial-sql.html>`__
- `PostgreSQL tutorial: foreign keys
  <https://www.postgresql.org/docs/current/tutorial-fk.html>`__
- `PostgreSQL 18 identity columns <https://www.postgresql.org/docs/18/ddl-identity-columns.html>`__,
  `UUID functions <https://www.postgresql.org/docs/18/functions-uuid.html>`__,
  and `constraints <https://www.postgresql.org/docs/18/ddl-constraints.html>`__
- `PostgreSQL 18 identifiers <https://www.postgresql.org/docs/18/sql-syntax-lexical.html>`__,
  `date/time types <https://www.postgresql.org/docs/18/datatype-datetime.html>`__,
  and `date/time functions <https://www.postgresql.org/docs/18/functions-datetime.html>`__
- `PostgreSQL 18 triggers <https://www.postgresql.org/docs/18/sql-createtrigger.html>`__
  and `JSON types and indexing <https://www.postgresql.org/docs/18/datatype-json.html>`__
- `PostgreSQL window functions
  <https://www.postgresql.org/docs/current/functions-window.html>`__
- `PostgreSQL aggregate functions
  <https://www.postgresql.org/docs/current/functions-aggregate.html>`__
- `PostgreSQL 18 SELECT <https://www.postgresql.org/docs/18/sql-select.html>`__
  and `TRUNCATE <https://www.postgresql.org/docs/18/sql-truncate.html>`__
- `PostgreSQL set-returning functions
  <https://www.postgresql.org/docs/current/functions-srf.html>`__
- `MySQL 8.4 optimization and indexes
  <https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html>`__
- `MySQL 8.4 JOIN <https://dev.mysql.com/doc/refman/8.4/en/join.html>`__,
  `TRUNCATE TABLE <https://dev.mysql.com/doc/refman/8.4/en/truncate-table.html>`__,
  and `statements that cause an implicit commit
  <https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html>`__
- `MySQL window function concepts
  <https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html>`__
- `MySQL common table expressions
  <https://dev.mysql.com/doc/refman/8.4/en/with.html>`__
- `PostgreSQL transaction isolation <https://www.postgresql.org/docs/current/transaction-iso.html>`__
