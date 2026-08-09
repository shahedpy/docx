SQL
===

.. figure:: assets/sql-topic-map.svg
   :alt: Relational Integrity and Performance showing Primary key, Foreign key, Index, Transaction
   :align: center
   :width: 100%
   :class: topic-infographic

   Constraints protect valid data; indexes accelerate access; transactions protect multi-step
   changes.

Keys
----

Primary Key
~~~~~~~~~~~

.. code:: sql

   CREATE TABLE Customers (
     id int NOT NULL AUTO_INCREMENT,
     name varchar(55),
     PRIMARY KEY (id)
   );

Foreign Key
~~~~~~~~~~~

.. code:: sql

   CREATE TABLE PhoneNumbers (
     id int NOT NULL AUTO_INCREMENT,
     customer_id int NOT NULL,
     number varchar(55),
     type varchar(55),
     PRIMARY KEY (id),
     FOREIGN KEY (customer_id) REFERENCES Customers(id)
   );

Unique Constraint
~~~~~~~~~~~~~~~~~

A unique constraint prevents two rows from storing the same value for the
selected column or column group.

.. code:: sql

   CREATE TABLE Users (
     id int NOT NULL AUTO_INCREMENT,
     email varchar(255) NOT NULL,
     PRIMARY KEY (id),
     UNIQUE (email)
   );

Common Commands
---------------

The following examples use common MySQL/MariaDB syntax. Other databases may
use different commands for listing databases and tables.

.. code:: sql

   CREATE DATABASE app_db;
   USE app_db;
   SHOW DATABASES;
   SHOW TABLES;

Create a table:

.. code:: sql

   CREATE TABLE products (
     id int NOT NULL AUTO_INCREMENT,
     name varchar(120) NOT NULL,
     price decimal(10, 2) NOT NULL,
     in_stock boolean NOT NULL DEFAULT true,
     created_at datetime NOT NULL,
     PRIMARY KEY (id)
   );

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

CRUD Operations
---------------

.. code:: sql

   INSERT INTO products (name, price, created_at)
   VALUES ('Keyboard', 49.99, '2026-08-09 10:00:00');

   SELECT id, name, price
   FROM products
   WHERE in_stock = true;

   UPDATE products
   SET price = 44.99
   WHERE id = 1;

   DELETE FROM products
   WHERE id = 1;

Use a ``WHERE`` clause for ``UPDATE`` and ``DELETE`` unless the intended
operation affects every row.

Joins and Aggregation
---------------------

Join related tables through their keys:

.. code:: sql

   SELECT c.name, p.number, p.type
   FROM Customers AS c
   INNER JOIN PhoneNumbers AS p
     ON p.customer_id = c.id;

Aggregate rows by group:

.. code:: sql

   SELECT customer_id, COUNT(*) AS phone_count
   FROM PhoneNumbers
   GROUP BY customer_id;

SQL Query Execution Order
-------------------------

SQL is written in one order, but the logical query processing order is easier
to reason about like this:

1. ``FROM`` and ``JOIN`` choose source tables and combine rows.
2. ``ON`` applies join conditions.
3. ``WHERE`` filters individual rows.
4. ``GROUP BY`` groups remaining rows.
5. ``HAVING`` filters grouped results.
6. ``SELECT`` computes the output columns.
7. ``DISTINCT`` removes duplicate result rows.
8. ``ORDER BY`` sorts the final result.
9. ``LIMIT`` or ``OFFSET`` returns the requested slice.

.. code:: sql

   SELECT department_id, COUNT(*) AS employee_count
   FROM employees
   WHERE active = true
   GROUP BY department_id
   HAVING COUNT(*) > 5
   ORDER BY employee_count DESC
   LIMIT 10;

Indexes
-------

An index speeds up database queries by giving the database a faster lookup path
for selected columns.

.. code:: sql

   CREATE INDEX idx_customers_name
   ON Customers (name);

Indexes improve read performance, but they add storage cost and make writes a
little slower because the index must also be updated.

Views
-----

A view stores a reusable query definition.

.. code:: sql

   CREATE VIEW active_products AS
   SELECT id, name, price
   FROM products
   WHERE in_stock = true;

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

Transaction
-----------

A transaction groups database operations so they either all succeed or all fail.

.. code:: sql

   START TRANSACTION;

   UPDATE accounts
   SET balance = balance - 100
   WHERE id = 1;

   UPDATE accounts
   SET balance = balance + 100
   WHERE id = 2;

   COMMIT;

If one step fails, the transaction can be rolled back so the database does not
keep partial changes.

ACID
----

ACID describes the reliability guarantees expected from database transactions.

- **Atomicity** - All operations in a transaction succeed, or none are kept.
- **Consistency** - Data moves from one valid state to another valid state.
- **Isolation** - Concurrent transactions do not corrupt each other's results.
- **Durability** - Committed data survives crashes and restarts.
