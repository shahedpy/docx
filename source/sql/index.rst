SQL
===

Visual Summary
--------------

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

Index
~~~~~

An index speeds up database queries by giving the database a faster lookup path
for selected columns.

.. code:: sql

   CREATE INDEX idx_customers_name
   ON Customers (name);

Indexes improve read performance, but they add storage cost and make writes a
little slower because the index must also be updated.

Transaction
~~~~~~~~~~~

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
~~~~

ACID describes the reliability guarantees expected from database transactions.

- **Atomicity** - All operations in a transaction succeed, or none are kept.
- **Consistency** - Data moves from one valid state to another valid state.
- **Isolation** - Concurrent transactions do not corrupt each other's results.
- **Durability** - Committed data survives crashes and restarts.

Constraint
----------

Unique
~~~~~~

Create table with three columns
-------------------------------

.. code:: sql

   CREATE TABLE t (
     id INT PRIMARY KEY,
     name VARCHAR NOT NULL,
     price INT DEFAULT 0
   );

Search Commnad
--------------

.. code:: sql

   SELECT *
   FROM `employee`
   WHERE CONCAT(`id`,`emp_name`,`salary`)
   LIKE '%Z%';

Usefull Command
---------------

.. code:: sql

   GROUP BY
   ORDER BY

.. code:: sql

   SELECT firstname, lastname, city, number, type 
   FROM Customers, PhoneNumbers
   WHERE Customers.id = PhoneNumbers.customer_id
