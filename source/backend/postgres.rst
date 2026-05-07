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

   dropdb one_rhd_db


Create a new database:

.. code-block:: bash

   createdb one_rhd_db


Database Backup and Restore
----------------------------

Restore a database from a PostgreSQL dump file:

.. code-block:: bash

   psql one_rhd_db -f [path_to_dump_file].sql
