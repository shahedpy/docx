SQL
===

Examples use MySQL-style SQL, including ``AUTO_INCREMENT`` and ``DATE_FORMAT``.
Check dialect and version support before adapting them to PostgreSQL or SQLite.

Relational model
----------------

A relational table stores rows (records) in named columns (fields).
A schema defines the columns and their data types. Keys identify rows
and connect related tables; queries read or change the stored data.
Learn the common types below before creating tables and constraints.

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

.. _sql-keys:

Keys
----

.. figure:: assets/sql-topic-map.svg
   :alt: Customers has a primary key and PhoneNumbers has its own primary key plus a foreign key to
         Customers. Matching example rows make the relation visible. An index adds a lookup
         structure with write/storage costs, while a transaction groups related changes for commit
         or rollback.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keys relate rows; indexes and transactions solve separate concerns.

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

.. figure:: assets/sql-logical-query-order.svg
   :alt: A simple SELECT is reasoned about as FROM/JOIN with ON, then WHERE row filtering, GROUP BY
         aggregation and HAVING group filtering, SELECT projection and DISTINCT, then ORDER BY and
         LIMIT/OFFSET. This is logical processing, not a promise about the optimizer physical
         execution plan.
   :align: center
   :width: 100%
   :class: topic-infographic

   Written clause order differs from the logical order used to reason about a query.

.. code:: sql

   SELECT department_id, COUNT(*) AS employee_count
   FROM employees
   WHERE active = true
   GROUP BY department_id
   HAVING COUNT(*) > 5
   ORDER BY employee_count DESC
   LIMIT 10;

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

An index speeds up database queries by giving the database a faster lookup path
for selected columns.

.. code:: sql

   CREATE INDEX idx_customers_name
   ON Customers (name);

Indexes improve read performance, but they add storage cost and make writes a
little slower because the index must also be updated.

.. _sql-views:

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

.. _sql-transaction:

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

This illustrates grouping only. A real transfer must verify both accounts,
permissions, amount, currency, and sufficient funds; lock or conditionally
update the relevant rows, check affected-row counts, and roll back on failure.
Application code must handle errors and issue ``ROLLBACK``; a failed statement
does not universally roll back the whole transaction automatically.

.. _sql-acid:

ACID
----

ACID describes the reliability guarantees expected from database transactions.

- **Atomicity** - All operations in a transaction succeed, or none are kept.
- **Consistency** - Data moves from one valid state to another valid state.
- **Isolation** - Controls visibility and interference between concurrent
  transactions; the chosen level determines which anomalies remain possible.
- **Durability** - Committed data survives crashes and restarts.

Isolation and Schema Design
---------------------------

Isolation levels differ between database engines. Read Committed generally
prevents dirty reads, but repeated queries can observe newer committed data.
Serializable provides behavior equivalent to some serial execution, often at
the cost of blocking or transaction retries. Use the engine's documentation,
constraints, and two-session tests to validate the operation's invariant.

Normalize relational schemas to avoid update anomalies: keep one fact in one
canonical place and connect entities through keys. For example, store a
customer's address with the customer and reference that customer from orders,
unless an order deliberately stores a historical shipping-address snapshot.
Denormalize only for a measured access pattern and define how copies stay in
sync. Constraints protect data regardless of which application writes it.

References
----------

- `MySQL window function concepts
  <https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html>`__
- `MySQL common table expressions
  <https://dev.mysql.com/doc/refman/8.4/en/with.html>`__
- `PostgreSQL transaction isolation <https://www.postgresql.org/docs/current/transaction-iso.html>`__
