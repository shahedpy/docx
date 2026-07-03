Remove postgres from Centos
===========================

To completely uninstall PostgreSQL from CentOS 7, you need to remove the
PostgreSQL packages and associated data directories. Here are the steps
to do this:

Step 1: Stop PostgreSQL Service
-------------------------------

First, make sure that the PostgreSQL service is stopped:

.. code:: bash

   sudo systemctl stop postgresql

Step 2: Remove PostgreSQL Packages
----------------------------------

Remove the PostgreSQL packages using the following command:

.. code:: bash

   sudo yum remove postgresql-server postgresql-contrib

This will remove the PostgreSQL server and contrib packages. ## Step 3:
Remove Data Directories You may also want to remove the data directories
to ensure a clean uninstall. The default data directory is usually
located at ``/var/lib/pgsql/``. Use the following command to remove it:

.. code:: bash

   sudo rm -rf /var/lib/pgsql/

Step 4: Remove Configuration Files
----------------------------------

Remove the PostgreSQL configuration files:

.. code:: bash

   sudo rm -rf /etc/postgresql/

Step 5: Remove PostgreSQL User and Group
----------------------------------------

Remove the PostgreSQL user and group:

.. code:: bash

   sudo userdel postgres
   sudo groupdel postgres

Step 6: Clean Yum Cache
-----------------------

Clean the Yum cache to remove any leftover files:

.. code:: bash

   sudo yum clean all

Step 7: Verify Removal
----------------------

Verify that PostgreSQL is no longer installed by checking for any
remaining PostgreSQL packages:

.. code:: bash

   rpm -qa | grep postgres

If the command returns no output, it means PostgreSQL has been
successfully uninstalled. ## Note: - Be careful when using the rm -rf
command, as it deletes files and directories without confirmation. -
Ensure you have backups of any important data before proceeding with the
uninstallation. - Keep in mind that these steps assume a standard
installation of PostgreSQL on CentOS 7. If you installed PostgreSQL in a
different way, some paths and commands might vary.
