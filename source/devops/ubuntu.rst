Ubuntu Server Preparation
=========================

.. figure:: assets/ubuntu-server-preparation-topic-map.svg
   :alt: A server cutaway separates administrative identity and sudo access, operating-system
         updates, development/GDAL dependencies, and PostgreSQL/PostGIS. Setup order and
         verification are annotated without implying that permissions are a data-processing stage.
   :align: center
   :width: 100%
   :class: topic-infographic

   Prepare the host before installing the spatial database services.

Prerequisites
-------------

- You need an account with sudo privileges on the target machine.

Gain root-like privileges
-------------------------

On Ubuntu systems it's common to use `sudo` rather than a root password. To get an interactive root shell:

.. code-block:: bash

    sudo -i

Create a new user
-----------------

Run the following to add a user (replace ``username`` with your chosen login):

.. code-block:: bash

    sudo adduser username

.. note::
   Replace ``username`` with the desired username for the new account.

Add the user to the ``sudo`` group
----------------------------------

This grants the new account sudo privileges:

.. code-block:: bash

    sudo usermod -aG sudo username

Configure sudoers for passwordless sudo (optional)
---------------------------------------------------

To allow a user to run sudo commands without entering a password:

.. code-block:: bash

    sudo EDITOR=nano visudo

Then add the following line at the end of the file:

.. code-block:: text

    username ALL=(ALL) NOPASSWD: ALL

.. note::
   Replace ``username`` with the actual username. Be careful when editing the sudoers file, as syntax errors can lock you out of sudo access.

Switch to the new user
----------------------

To log in as the new user (for testing the account):

.. code-block:: bash

    su - username

Update package lists and upgrade
--------------------------------

Refresh apt indexes and apply available upgrades:

.. code-block:: bash

    sudo apt update && sudo apt upgrade -y

Optional: reboot after major upgrades
-------------------------------------

If the upgrade includes kernel or critical packages, reboot the server:

.. code-block:: bash

    sudo reboot

Install base tools:

.. code-block:: bash

    sudo apt install nano wget git nginx firewalld -y

Enable nginx to start on boot:

.. code-block:: bash

    sudo systemctl enable --now nginx

Use one firewall manager. Do not enable firewalld alongside an active UFW
configuration. Ensure SSH is permitted in the active zone and keep console
access available before changing firewall state:

.. code-block:: bash

    # On a fresh host with firewalld stopped, prepare its permanent default zone.
    sudo firewall-offline-cmd --add-service=ssh
    sudo firewall-offline-cmd --add-service=http
    sudo firewall-offline-cmd --add-service=https
    sudo systemctl enable --now firewalld
    sudo firewall-cmd --get-active-zones
    # Replace public with the zone receiving the server interface.
    FIREWALL_ZONE=public
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --add-service=ssh
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=ssh
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=http
    sudo firewall-cmd --zone="$FIREWALL_ZONE" --permanent --add-service=https
    sudo firewall-cmd --reload

Use ``firewall-offline-cmd`` only while firewalld is stopped. For an existing
running firewall, begin with the active-zone check and preserve its policy.

Install development and optional dependencies
----------------------------------------------

To install a comprehensive set of development libraries and tools:

.. code-block:: bash

    sudo apt update
    sudo apt install -y \
      libbz2-dev libcairo2 libcairo2-dev libcrypto++-dev \
      libexpat1-dev gdal-bin libgdal-dev libffi-dev \
      libpcap-dev libcurl4-openssl-dev libxml2-dev \
      libncurses-dev libssl-dev proj-bin libproj-dev \
      python3-dev libpango-1.0-0 libpango1.0-dev \
      libreadline-dev sqlite3 libsqlite3-dev tk-dev \
      liblzma-dev libxerces-c-dev zlib1g-dev

Install GDAL
----------------
To install GDAL, which is a translator library for raster and vector geospatial data formats:

.. code-block:: bash

    sudo apt install gdal-bin libgdal-dev -y
    ogrinfo --version

Install postgres
----------------
To install PostgreSQL and its contrib package:

.. code-block:: bash

    sudo apt install postgresql postgresql-contrib -y

Install postgis
----------------
To install PostGIS, which adds spatial capabilities to PostgreSQL:

.. code-block:: bash

    pg_lsclusters
    apt search postgresql | grep postgis

Install the ``postgresql-VERSION-postgis-3`` package matching the actual server
major version, plus ``postgis`` for its command-line tools. Do not assume version
14 on a newer Ubuntu release. In the selected application database, enable and
verify the extension with an account permitted to create it:

.. code-block:: sql

    CREATE EXTENSION IF NOT EXISTS postgis;
    SELECT PostGIS_Full_Version();
