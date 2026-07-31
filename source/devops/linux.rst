=====
Linux
=====

Visual Summary
--------------

.. figure:: assets/linux-topic-map.svg
   :alt: Linux Administration Model showing Identity, Files and commands, Processes, Systemd
   :align: center
   :width: 100%
   :class: topic-infographic

   Permissions and service state explain most day-to-day Linux administration outcomes.

User and Group Management
=========================

To create a new user:

.. code-block:: bash

	sudo useradd -m username

To create a new group:

.. code-block:: bash

	sudo groupadd groupname

To add a user to a group:

.. code-block:: bash

	sudo usermod -aG groupname username

To create a new user with a specific home directory and shell:

.. code-block:: bash

	sudo useradd -m -d /backup/username -s /bin/bash username

To set a password for the new user:

.. code-block:: bash

	sudo passwd username

To lock a user account (prevent login):

.. code-block:: bash

	sudo passwd -l username

To unlock a user account:

.. code-block:: bash

	sudo passwd -u username

To delete a user account:

.. warning::

    Confirm the username before continuing. Removing an account can prevent
    access to files and services that still depend on its numeric user ID.

.. code-block:: bash

    sudo userdel username

To remove a user's mail spool (if it exists):

.. warning::

    This permanently deletes the selected user's local mail spool.

.. code-block:: bash

    sudo rm /var/mail/username


Common Linux Commands
=====================

Show the operating system release information:

.. code-block:: bash

    cat /etc/os-release

List block devices, partitions, and mount points:

.. code-block:: bash

    lsblk

Systemd Services
----------------

The following are common systemd services and a short description of each.

- ``systemd-journald`` -- Collect log messages from the system and apps
- ``systemd-resolved`` -- Provides DNS resolution and caching for the system
- ``systemd-networkd`` -- Manage network configuration and connectivity
- ``systemd-timesyncd`` -- Synchronize system clock via NTP servers
- ``systemd-logind`` -- Manage user logins, sessions and power-related events
- ``systemd-hostnamed`` -- Manage system hostname and related settings
- ``systemd-localed`` -- Handle system language and regional settings
- ``systemd-homed`` -- Manage user home directories in a flexible way
- ``systemd-coredump`` -- Manage core dumps from crashed processes
- ``systemd-rfkill`` -- Control radio device states (e.g., WiFi, Bluetooth)
- ``systemd-modules-load`` -- Load configured kernel modules upon boot
- ``systemd-machined`` -- Track locally running VMs or containers
- ``systemd-importd`` -- Download and import disk images for containers
- ``systemd-oomd`` -- Proactively kill processes to avoid out-of-memory
- ``systemd-pstore`` -- Manage persistent storage of kernel crash logs
- ``systemd-bsod`` -- Display boot-time emergency log message
- ``systemd-udevd`` -- Handle events from peripheral devices
- ``systemd-timedated`` -- Manage system time settings
- ``systemd-boot`` -- Simple UEFI boot manager
