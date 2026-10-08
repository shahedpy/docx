PostgreSQL Operations
=====================

Overview
--------

This page is the canonical reference for routine PostgreSQL connection, role,
database, permission, backup, and restore tasks.

Replace uppercase example values such as ``DB_NAME`` and ``DB_USER`` before
running a command. Use a role with only the privileges required for the task.

Connect to PostgreSQL
---------------------

Open ``psql`` as the local ``postgres`` operating-system user:

.. code-block:: bash

   sudo -u postgres psql

Connect over TCP with an explicit role, database, and host:

.. code-block:: bash

   psql -U DB_USER -d DB_NAME -h DB_HOST

Inside ``psql``, inspect the current connection or exit:

.. code-block:: psql

   \conninfo
   \q

Manage Roles
------------

List roles:

.. code-block:: psql

   \du

Create an application login role:

.. code-block:: sql

   CREATE ROLE app_user
   WITH LOGIN;

Use a dedicated runtime role with only the privileges the application needs;
keep migration and administrative permissions in separate roles. Set the
password interactively with ``\password app_user`` in ``psql`` so it is not
written into a SQL file or shell command. For remote connections, require TLS
and verify the server certificate according to the application's connection
configuration.

.. _change-postgres-password-1:

Change a Role Password
~~~~~~~~~~~~~~~~~~~~~~

Use ``\password`` to avoid placing the new password in shell history or a SQL
script:

.. code-block:: psql

   \password app_user

Manage Databases
----------------

.. _create-database-1:

Create a Database
~~~~~~~~~~~~~~~~~

Create a database owned by the application role:

.. code-block:: sql

   CREATE DATABASE app_database OWNER app_user;

The equivalent command-line workflow is:

.. code-block:: bash

   createdb --owner=app_user app_database

List and select databases:

.. code-block:: psql

   \l
   \c app_database

Delete a Database
~~~~~~~~~~~~~~~~~

.. warning::

   Deleting a database permanently removes its objects and data. Confirm the
   target name and verify that a usable backup exists before continuing.

Use the interactive option to require confirmation:

.. code-block:: bash

   dropdb --interactive DB_NAME

Verify that the database is no longer listed:

.. code-block:: psql

   \l

Manage Permissions
------------------

Grant the application role access to a database and its ``public`` schema:

.. code-block:: sql

   GRANT CONNECT ON DATABASE app_database TO app_user;
   GRANT USAGE ON SCHEMA public TO app_user;
   GRANT SELECT, INSERT, UPDATE, DELETE
   ON ALL TABLES IN SCHEMA public
   TO app_user;
   GRANT USAGE, SELECT, UPDATE
   ON ALL SEQUENCES IN SCHEMA public
   TO app_user;

Inspect database and object privileges:

.. code-block:: psql

   \l
   \dp

Back Up and Restore
-------------------

.. figure:: assets/postgresql-operations-topic-map.svg
   :alt: An administrator connects under a database role with limited privileges. PostgreSQL holds
         the working database. A backup exports recoverable data to an archive; a restore imports it
         into a separate test database. Verification checks rows, permissions, and usability rather
         than merely backup-file existence.
   :align: center
   :width: 100%
   :class: topic-infographic

   A backup becomes trustworthy when a restore test succeeds.

Create a plain-text SQL dump:

.. code-block:: bash

   pg_dump -d DB_NAME -f DB_NAME.sql

Create an empty restore target from ``template0``:

.. code-block:: bash

   createdb -T template0 RESTORED_DB_NAME

Restore the dump and stop on the first SQL error:

.. code-block:: bash

   psql -X --set ON_ERROR_STOP=on -d RESTORED_DB_NAME -f DB_NAME.sql

Verification
------------

Connect to the restored database and list its tables:

.. code-block:: bash

   psql -d RESTORED_DB_NAME

.. code-block:: psql

   \conninfo
   \dt

Related Topics
--------------

- :doc:`PostGIS <post_gis>`
- :doc:`Uninstall PostgreSQL on RHEL-family Linux <uninstall_from_rhel>`
- :doc:`DevSecOps and Software Supply Chain Security <../devops/security>`
- `Official PostgreSQL client reference
  <https://www.postgresql.org/docs/current/reference-client.html>`__
- `Official PostgreSQL backup and restore guide
  <https://www.postgresql.org/docs/current/backup.html>`__

.. toctree::
   :maxdepth: 2
   :caption: PostgreSQL Topics
   :hidden:

   post_gis
   uninstall_from_rhel
