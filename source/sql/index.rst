SQL
===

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
