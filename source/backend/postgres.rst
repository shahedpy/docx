PostgreSQL
==========

User and Role Management
------------------------

Create a superuser role:

.. code-block:: sql

   CREATE ROLE postgres WITH LOGIN SUPERUSER;


Database Operations
-------------------

Drop an existing database:

.. code-block:: bash

   dropdb <database_name>


Create a new database:

.. code-block:: bash

   createdb <database_name>


Database Backup and Restore
----------------------------

Restore a database from a PostgreSQL dump file:

.. code-block:: bash

   psql <database_name> -f [path_to_dump_file].sql
