Linux
=====

Systemd Services
===================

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

Common Linux Commands
=====================

Show the operating system release information:

.. code-block:: bash

	cat /etc/os-release

List block devices, partitions, and mount points:

.. code-block:: bash

	lsblk
