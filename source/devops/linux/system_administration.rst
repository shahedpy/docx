Linux System Administration, Filesystems, and Storage
=====================================================

This guide connects common Linux administration tasks to the files and
services they affect. It covers filesystem layout, mounted storage, resource
inspection, and safe operational changes. Use the
:doc:`command reference <commands>` for command syntax and the
:doc:`server health checks <../server_health_checks>` page to diagnose
resource pressure.

Filesystem Layout
-----------------

Linux presents local disks, virtual filesystems, and mounted network storage
through one directory tree rooted at ``/``. Common top-level paths include:

.. list-table:: Common filesystem paths
   :header-rows: 1
   :widths: 22 78

   * - Path
     - Typical contents
   * - ``/``
     - The root directory at the top of the complete filesystem tree.
   * - ``/etc``
     - Host and service configuration.
   * - ``/home``
     - Regular users' home directories.
   * - ``/var``
     - Mutable service data, logs, package metadata, and queues.
   * - ``/tmp``
     - Temporary files, often cleaned automatically.
   * - ``/usr``
     - Distribution-managed programs, libraries, and shared resources.
   * - ``/opt``
     - Add-on application packages.
   * - ``/root``
     - The root administrator's home directory; it is not the filesystem root ``/``.
   * - ``/dev``
     - Device interfaces.
   * - ``/proc`` and ``/sys``
     - Kernel and process information exposed through virtual filesystems.
   * - ``/run``
     - Volatile runtime state since boot.

The exact layout depends on the distribution and installed services. Keep
application state in a documented application data directory instead of
editing distribution-managed files under ``/usr``.

The `Filesystem Hierarchy Standard
<https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html>`__
describes common locations and their intended roles. Distributions and
individual systems may vary, so check local documentation before relying on a
path for application data.

Inspect Disks, Mounts, and Space
--------------------------------

Check the device-to-filesystem-to-mount relationship before changing storage:

.. code-block:: bash

   lsblk -f
   findmnt
   df -hT
   df -i
   sudo blkid

``lsblk -f`` lists block devices, filesystem types, labels, and UUIDs.
``findmnt`` shows mounted filesystems and their options. ``df -hT`` reports
space by mounted filesystem; ``df -i`` reports inode use, which can reach its
limit even when byte capacity remains. Find large directories on a filesystem
with GNU ``du``:

.. code-block:: bash

   sudo du -xhd1 /var | sort -h

The ``-x`` option keeps the scan on one filesystem. Confirm a large directory
is actually disposable before deleting or rotating its contents.

Block, File, and Object Storage
-------------------------------

* **Block storage** presents a disk device that an operating system formats
  and mounts. It is common for virtual-machine disks and database volumes.
* **File storage** exposes shared paths through protocols such as NFS or SMB.
  Multiple clients can use a shared namespace when permissions and locking
  behavior are suitable.
* **Object storage** exposes objects through an API, usually with metadata and
  bucket or container names. It is a common fit for backups, uploads, and
  static assets, but it is not a POSIX filesystem by default.

Choose based on access pattern, durability, latency, sharing, and recovery
requirements. A storage snapshot or replica may help recovery but does not
replace an independent backup.

Mount a Filesystem Persistently
-------------------------------

For a new data volume, first confirm the device, filesystem, and mount UUID.
Formatting creates a new filesystem and erases existing data; follow the
storage provider's or distribution's procedure only when the device is
confirmed to be empty and intended for this use. Do not copy a device name
from an unrelated host.

Create a mount point and mount the existing filesystem by UUID:

.. code-block:: bash

   sudo install -d -m 0755 /srv/data
   sudo mount /dev/disk/by-uuid/FILESYSTEM_UUID /srv/data
   findmnt /srv/data

To mount it at boot, add a UUID-based entry to ``/etc/fstab`` after saving a
copy of the current file:

.. code-block:: text

   UUID=FILESYSTEM_UUID /srv/data ext4 defaults,nofail 0 2

Use the actual filesystem type and mount options. ``nofail`` lets boot
continue if the device is unavailable; omit it when the application must not
start without that data. Verify the entry before relying on a reboot:

.. code-block:: bash

   sudo findmnt --verify --verbose
   sudo mount -a
   findmnt /srv/data

Use the mount only after checking ownership and access for the service that
needs it. Do not recursively change permissions on a shared filesystem to
make an application error disappear.

Processes, Services, and Logs
-----------------------------

Inspect the service state and its recent journal entries before restarting a
production service:

.. code-block:: bash

   systemctl status SERVICE_NAME
   journalctl -u SERVICE_NAME --since "30 minutes ago"
   systemctl --failed

Read :doc:`Linux Command Reference <commands>` for package, process, and
systemd commands. For broader symptom-based checks, see
:doc:`Server Health Check Operations <../server_health_checks>`.

Related Topics
--------------

* :doc:`Linux Fundamentals <index>`
* :doc:`Bash Scripting and Task Automation <bash_scripting>`
* :doc:`SSH and a LAMP Web Server <ssh_and_lamp>`
* :doc:`Rsync <rsync>`
* :doc:`Backup and Disaster Recovery <../backup_recovery>`
