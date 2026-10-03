Uninstall PostgreSQL on RHEL-Family Linux
=========================================

.. figure:: assets/uninstall-postgresql-on-rhel-family-linux-topic-map.svg
   :alt: Identify installed PostgreSQL packages, units, cluster and data paths. Create and test a
         recoverable backup, stop and disable the service, then remove only the identified packages.
         The data directory is retained unless a separate explicit cleanup decision authorizes
         deletion.
   :align: center
   :width: 100%
   :class: topic-infographic

   Package removal and data deletion are separate decisions.

Overview
--------

Use this procedure for package-managed PostgreSQL installations on RHEL,
Rocky Linux, AlmaLinux, and related distributions. Package and service names
vary by distribution version and by whether PostgreSQL came from the operating
system repositories or the PostgreSQL Yum Repository.

Prerequisites
-------------

- Administrative access with ``sudo``
- A verified backup of every database that must be retained
- The exact PostgreSQL service and package names used by the host
- A maintenance window for applications that depend on the database

Identify the Installation
-------------------------

List installed PostgreSQL packages and matching systemd services:

.. code-block:: bash

   rpm -qa | grep -i '^postgresql'
   systemctl list-unit-files 'postgresql*'

Record the package and service names before continuing. Versioned packages
from the PostgreSQL Yum Repository may not use the same names as distribution
packages.

Back Up the Cluster
-------------------

Create a logical backup when the server is still running:

.. code-block:: bash

   sudo -u postgres pg_dumpall > POSTGRESQL_CLUSTER_BACKUP.sql

.. note::

   A cluster dump can contain role definitions and password hashes. Store the
   file securely and test restoration in a separate environment before relying
   on it.

Stop and Disable the Service
----------------------------

Replace ``POSTGRESQL_SERVICE`` with the exact unit found earlier:

.. code-block:: bash

   sudo systemctl stop POSTGRESQL_SERVICE
   sudo systemctl disable POSTGRESQL_SERVICE

Remove the Packages
-------------------

.. warning::

   DNF may remove dependent packages as part of the transaction. Review the
   complete transaction summary before confirming.

Pass the exact installed package names to DNF:

.. code-block:: bash

   sudo dnf remove PACKAGE_NAME_1 PACKAGE_NAME_2

Data Directory Cleanup
----------------------

Package removal may leave the database cluster on disk. Keep the data
directory until the backup has been restored and verified elsewhere.

Do not delete a path based only on a common default such as
``/var/lib/pgsql``. Before stopping the service, obtain the actual path with:

.. code-block:: sql

   SHOW data_directory;

Verification
------------

Repeat the inventory checks:

.. code-block:: bash

   rpm -qa | grep -i '^postgresql'
   systemctl list-unit-files 'postgresql*'
   command -v psql

No PostgreSQL server package or service should remain. The ``psql`` command
may still exist if a client-only package is intentionally retained.

Related Topics
--------------

- :doc:`PostgreSQL Operations <index>`
- `PostgreSQL packages for Red Hat-family Linux
  <https://www.postgresql.org/download/linux/redhat/>`__
