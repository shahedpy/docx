Postgres
========

Access server’s postgres database
---------------------------------

.. code:: bash

   sudo -u postgres psql

.. code:: bash

   psql -U postgres -h localhost

Exit
----

::

   \q

Login
-----

::

   sudo -i -u postgres

Change postgres password
------------------------

::

   ALTER USER postgres PASSWORD 'somepassword';

Logout
------

::

   exit

Create Database
---------------

::

   CREATE DATABASE <db_name>;

Database List
-------------

::

   \l

Create Role
-----------

::

   CREATE ROLE <role_name> WITH ENCRYPTED PASSWORD '<password>';

Grant
-----

::

   GRANT ALL PRIVILEGES ON DATABASE "<database_name>" to <username>;

Change Password
---------------

::

   \password

Login Permission
----------------

::

   ALTER ROLE "<role_name>" WITH LOGIN;

Different Permisson on db to user
---------------------------------

::

   psql <db_name> -c "GRANT ALL ON ALL TABLES IN SCHEMA public to <user>;"

::

   psql <db_name> -c "GRANT ALL ON ALL SEQUENCES IN SCHEMA public to <user>;"

::

   psql <db_name> -c "GRANT ALL ON ALL FUNCTIONS IN SCHEMA public to <user>;"

.. _change-postgres-password-1:

Change postgres password
------------------------

.. code:: bash

   ALTER USER postgres WITH PASSWORD 'new_password';

.. _create-database-1:

Create database
---------------

.. code:: bash

   CREATE DATABASE [database-name];

Delete database
---------------

.. code:: bash

   DROP DATABASE [database-name];

Quit database
-------------

.. code:: bash

   \q

List of database
----------------

.. code:: psql

   \l

Use database
------------

.. code:: psql

   \c database_name

List of table in database
-------------------------

.. code:: psql

   \dt

All tables in database
----------------------

.. code:: sql

   SELECT table_name FROM information_schema.tables WHERE table_schema='public'

::

   CREATE USER newuser WITH PASSWORD 'password';
   CREATE DATABASE newdatabase;
   ALTER DATABASE newdatabase OWNER TO newuser;
   GRANT ALL PRIVILEGES ON DATABASE newdatabase TO newuser;

== =============== ====================================
SL Description     Action
== =============== ====================================
01 Remove postgres `View <remove_postgres/index>`__
== =============== ====================================

.. toctree::
   :maxdepth: 2
   :caption: Postgres Topics

   post_gis
   remove_postgres/index
