.. _linux-administration-fundamentals:

.. legacy-anchor:: linux-administration-and-devops-interview-notes-30-core-questions

Linux Administration and DevOps Fundamentals
============================================

.. figure:: assets/linux-administration-topic-map.svg
   :alt: Thematic map of Linux administration fundamentals, organized into Kernel and Filesystems, Memory and Processes, Services and Logs, Networking, Security and Users, and File Utilities.
   :align: center
   :width: 100%
   :class: topic-infographic

   Linux concepts, diagnostic commands, and kernel mechanisms support reliable infrastructure operations.

This guide explains how user-space tools interact with the Linux kernel,
storage subsystems, process schedulers, and networking stacks. Follow the
topics in order for a foundation in Linux administration, then use the
command examples and incident triage checklist during operational work.

.. contents:: Table of Contents
   :depth: 2
   :local:

.. legacy-anchor:: domain-1-operating-system-architecture-filesystems

Operating System Architecture and Filesystems
---------------------------------------------

.. legacy-anchor:: q1-what-is-the-difference-between-linux-and-unix

Linux and Unix Compared
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Linux and Unix compared
   :header-rows: 1
   :widths: 18 41 41

   * - Aspect
     - Unix
     - Linux
   * - Type
     - A family of multitasking, multi-user operating systems.
     - An open-source, Unix-like operating system kernel that conforms to
       POSIX standards.
   * - Origin
     - Originally developed in the early 1970s at AT&T Bell Labs.
     - Created by Linus Torvalds in 1991, without AT&T code.
   * - Licensing and hardware
     - Unix codebases such as AIX, HP-UX, and Solaris are historically
       commercial, proprietary, and closely tied to specific vendor hardware
       architectures.
     - Packaged with GNU user-space utilities into distributions such as
       Ubuntu, Debian, RHEL, and Rocky Linux, which run on x86, ARM, RISC-V,
       and other hardware.

.. legacy-anchor:: q2-what-is-an-inode-in-a-linux-filesystem

Linux Filesystem Inodes
~~~~~~~~~~~~~~~~~~~~~~~

An **inode** (index node) is a fixed-size data structure on a Unix/Linux
filesystem that stores all metadata about a regular file or directory, except its
human-readable filename and actual data contents:

* **Stored Metadata**: File size, owner UID, group GID, file permissions (mode),
  timestamps (access, modification, change time), hard link count, and pointers
  to disk storage blocks.
* **Filename Separation**: Filenames are stored in directory tables, which map a
  string name to an inode number.
* **Inode Exhaustion**: A disk can run out of inodes (preventing new file
  creation) even when disk space is available, especially on systems with millions
  of tiny log or cache files. Inspect inode utilization with ``df -i``.

.. legacy-anchor:: q3-how-do-you-check-disk-space-usage-df-vs-du

Disk Space Usage with df and du
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``df -h`` (Disk Free)**: Inspects filesystem superblocks to report total,
  used, and available disk space in human-readable gigabytes/megabytes across all
  mounted filesystems.
* **``du -sh /path/*`` (Disk Usage)**: Recursively traverses directory trees to
  calculate the actual space consumed by individual files and folders.

.. code-block:: bash

   # View overall disk space across mounted filesystems
   df -h

   # View inode utilization
   df -i

   # Find the 10 largest directories under /var
   du -ah /var | sort -rh | head -n 10

.. legacy-anchor:: q6-what-is-a-linux-kernel-module

Linux Kernel Modules
~~~~~~~~~~~~~~~~~~~~

A **kernel module** is a compiled binary object (``.ko`` file) that can be
dynamically loaded into or unloaded from the running Linux kernel on demand,
without rebooting the physical machine or recompiling the core kernel.

* **Purpose**: Hardware device drivers (network cards, storage HBAs), filesystem
  drivers (XFS, Btrfs), and network security filters (Netfilter/iptables).
* **Key Commands**:

  .. code-block:: bash

     lsmod                          # List all currently loaded kernel modules
     modinfo e1000e                 # Show details and parameters for a module
     sudo modprobe overlay          # Dynamically load a module and dependencies
     sudo modprobe -r overlay       # Unload a module safely

.. legacy-anchor:: q10-what-is-the-difference-between-var-and-tmp

Persistent and Temporary Data in /var and /tmp
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``/var`` (Variable Data)**: Designed for persistent, dynamically changing
  data generated during normal system operation. Includes daemon logs
  (``/var/log``), package caches (``/var/cache``), database storage
  (``/var/lib/mysql``), and mail spools. Its contents survive system reboots.
* **``/tmp`` (Temporary Files)**: Intended for short-lived, transient files
  created by applications. On modern Linux distributions, ``/tmp`` is frequently
  mounted as an in-memory **tmpfs** filesystem or automatically purged on system
  reboot and by systemd-tmpfiles aging jobs.

.. legacy-anchor:: q28-what-is-a-mount-point-in-linux

Linux Mount Points
~~~~~~~~~~~~~~~~~~

A **mount point** is an existing directory in the unified Linux directory tree
onto which a storage filesystem located on a block device or network share is
attached and made accessible to user-space processes.

.. code-block:: bash

   # Mount an ext4 partition to /mnt/data
   sudo mount /dev/sdb1 /mnt/data

   # Unmount the filesystem cleanly
   sudo umount /mnt/data

   # Persistent mounts are defined in /etc/fstab using device UUIDs
   UUID=3b8f1a2c-4d5e...  /mnt/data  ext4  defaults,noatime  0  2

.. legacy-anchor:: domain-2-process-management-memory-storage

Process Management, Memory, and Storage
---------------------------------------

.. legacy-anchor:: q7-how-do-you-find-a-process-by-name

Process Lookup by Name
~~~~~~~~~~~~~~~~~~~~~~

Use ``pgrep`` or ``pidof`` to look up Process IDs (PIDs) without manually parsing
``ps aux`` through ``grep``:

.. code-block:: bash

   # Find PIDs matching process name
   pgrep -l nginx

   # Find exact PID of an executable binary
   pidof mysqld

   # Find full command-line matches
   pgrep -fa "python.*worker"

.. legacy-anchor:: q8-what-is-swap-space-and-how-do-you-monitor-it

Swap Space and Monitoring
~~~~~~~~~~~~~~~~~~~~~~~~~

**Swap space** is dedicated storage on a disk drive (either a raw partition or a
swap file) that the Linux virtual memory manager uses as an extension of
physical RAM. When RAM becomes full, inactive memory pages are paged out to swap
to prevent Out-Of-Memory (OOM) crashes.

.. code-block:: bash

   # Check active swap devices and usage
   swapon --show
   free -h

   # Adjust kernel swappiness (0 = aggressive RAM retention, 60 = default, 100 = aggressive swap)
   sysctl vm.swappiness

.. legacy-anchor:: q11-what-is-a-zombie-process-in-linux

Zombie Processes
~~~~~~~~~~~~~~~~

A **zombie process** (also known as a *defunct* process) is a process that has
completed execution and exited, but its entry remains in the operating system's
process table:

* **Root Cause**: The parent process created the child via ``fork()``, but has
  not yet read the child's exit status code using the ``wait()`` or ``waitpid()``
  system call.
* **Resource Impact**: A zombie consumes no CPU or physical RAM, but occupies one
  of the system's finite Process IDs (PIDs).
* **Resolution**: You cannot terminate a zombie with ``kill -9`` because it is
  already dead. To clean it up, signal or terminate the **parent process** so the
  zombie is adopted by PID 1 (``systemd``), which immediately reaps it.

.. code-block:: bash

   # Find zombie processes in the process table
   ps aux | grep 'Z'
   ps -eo pid,ppid,stat,cmd | grep '[Zz]'

.. legacy-anchor:: q19-what-is-ulimit-and-how-is-it-used

Resource Limits with ulimit
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``ulimit`` shell builtin displays and enforces resource consumption limits
for the current shell session and its child processes:

* **Key Limits**: Maximum open file descriptors (``-n``), maximum user processes
  (``-u``), maximum virtual memory (``-v``), and core dump file size (``-c``).
* **Hard vs. Soft Limits**: Soft limits are enforced limits that users can raise
  up to the hard limit ceiling. Hard limits can only be raised by ``root``.
* **Configuration**: Permanent system limits are configured in
  ``/etc/security/limits.conf`` or systemd unit files (``LimitNOFILE=65536``).

.. code-block:: bash

   # Display all current soft resource limits
   ulimit -a

   # Increase maximum open file descriptors to 65,535 for the session
   ulimit -n 65535

.. legacy-anchor:: q20-how-do-you-inspect-and-monitor-cpu-utilization

CPU Utilization Monitoring
~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``top`` / ``htop``**: Interactive, real-time monitors displaying system load
  averages (1, 5, 15 minutes), user CPU (``%us``), system CPU (``%sy``), and I/O
  wait (``%wa``).
* **``mpstat -P ALL 1``**: Part of ``sysstat``; displays real-time per-core CPU
  breakdowns to identify single-thread bottlenecks.
* **``uptime``**: Quickly shows load averages relative to physical CPU core count.

.. legacy-anchor:: q21-what-is-raid-and-what-are-its-common-levels

RAID Levels and Trade-offs
~~~~~~~~~~~~~~~~~~~~~~~~~~

**RAID (Redundant Array of Independent Disks)** combines multiple physical hard
drives into a single logical storage array to improve fault tolerance, throughput,
or storage capacity:

.. list-table::
   :widths: 15 20 25 40
   :header-rows: 1

   * - RAID Level
     - Primary Benefit
     - Minimum Disks
     - Architectural Trade-off
   * - **RAID 0**
     - Striping (Speed)
     - 2
     - High performance, **zero** fault tolerance (single drive failure loses all data)
   * - **RAID 1**
     - Mirroring (Safety)
     - 2
     - 100% redundancy, 50% storage capacity efficiency
   * - **RAID 5**
     - Distributed Parity
     - 3
     - Tolerates 1 drive failure, balanced read throughput, slow rebuilds
   * - **RAID 6**
     - Dual Parity
     - 4
     - Tolerates 2 simultaneous disk failures; enterprise standard
   * - **RAID 10**
     - Striped Mirrors (1+0)
     - 4
     - High I/O performance and redundancy; requires 50% capacity overhead

.. legacy-anchor:: q22-what-is-lvm-logical-volume-manager

Logical Volume Management (LVM)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Logical Volume Management (LVM)** provides an abstraction layer between
physical block storage devices and Linux filesystems, allowing administrators to
dynamically resize, allocate, and snapshot storage volumes without taking systems
offline:

* **Physical Volumes (PV)**: Raw hard drives or partitions initialized for LVM
  (``pvcreate /dev/sdb``).
* **Volume Groups (VG)**: Storage pools aggregating multiple PVs into a single
  shared storage resource (``vgcreate vg_data /dev/sdb /dev/sdc``).
* **Logical Volumes (LV)**: Virtual partitions carved out of a Volume Group that
  are formatted with filesystems (``lvcreate -L 50G -n lv_app vg_data``).
* **Key Advantage**: Online expansion via ``lvextend -r -L +20G /dev/vg_data/lv_app``.

.. legacy-anchor:: domain-3-services-scheduling-automation

Services, Scheduling, and Automation
------------------------------------

.. legacy-anchor:: q4-what-is-a-cron-job-and-how-is-it-configured

Cron Job Scheduling and Configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **cron job** is an automated background task scheduled to run at recurring
fixed dates, times, or intervals managed by the ``cron`` daemon:

* **Syntax**: Five time-and-date fields followed by the command to execute:
  ``minute (0-59)``, ``hour (0-23)``, ``day of month (1-31)``, ``month (1-12)``,
  ``day of week (0-7, 0 and 7 = Sunday)``.
* **Editing**: Run ``crontab -e`` to edit the current user's cron table, and
  ``crontab -l`` to view scheduled tasks.

.. code-block:: text

   # Run a database backup script every night at 2:30 AM
   30 2 * * * /opt/scripts/backup-db.sh >> /var/log/backup.log 2>&1

   # Run a healthcheck every 15 minutes
   */15 * * * * /usr/local/bin/check-health.sh

.. legacy-anchor:: q14-how-do-you-manage-systemd-services

Systemd Service Management
~~~~~~~~~~~~~~~~~~~~~~~~~~

Modern Linux distributions use **systemd** as the init system (PID 1) and service
manager. Control services using ``systemctl``:

.. code-block:: bash

   # Inspect service runtime state, PID, memory, and recent journal logs
   sudo systemctl status nginx

   # Start, stop, and restart a daemon
   sudo systemctl start nginx
   sudo systemctl stop nginx
   sudo systemctl restart nginx

   # Enable service to boot automatically on system startup
   sudo systemctl enable nginx

   # List all currently active service units
   systemctl list-units --type=service --state=running

.. legacy-anchor:: q18-how-do-you-inspect-system-logs

System Log Inspection
~~~~~~~~~~~~~~~~~~~~~

Linux services commonly send events to the systemd journal, write text files
under ``/var/log``, or use both. Prefer the journal for system and service
messages; use a service-owned directory under ``/var/log`` when an application
needs log files or another tool collects them.

.. list-table:: Common log locations
   :header-rows: 1
   :widths: 25 75

   * - Location
     - Typical contents
   * - ``/var/log``
     - Distribution and system service logs; exact filenames differ by distribution.
   * - ``/var/log/myapp/``
     - Logs owned by one application, grouped by purpose such as ``backup/`` or ``application/``.
   * - systemd journal
     - Structured service, kernel, and boot events queried with ``journalctl``.

**Journal inspection**:

.. code-block:: bash

   # Show recent service events and follow new entries
   journalctl -u nginx --since "1 hour ago"
   journalctl -u nginx -f

**Choose one rotation owner.** A script may create one dated file per run or
append to a stable filename. Dated files make each run easy to identify, but
the application or a separate retention job must also compress and remove old
files. For a long-running service, a stable path such as
``/var/log/myapp/backup/database.log`` plus ``logrotate`` provides one place to
set rotation and retention policy. Do not have both the script and
``logrotate`` rename the same files.

A small application might organize its files like this:

.. code-block:: text

   /var/log/myapp/
   ├── application/app.log
   ├── backup/database.log
   ├── backup/media.log
   └── deployment/deploy.log

Create a service directory with ownership and permissions that let only the
service account and approved operators read its logs:

.. code-block:: bash

   sudo install -d -o myapp -g myapp -m 0750 /var/log/myapp/backup

An example ``/etc/logrotate.d/myapp`` policy is:

.. code-block:: text

   /var/log/myapp/backup/*.log {
       daily
       rotate 90
       maxage 90
       missingok
       notifempty
       compress
       delaycompress
       dateext
       dateformat -%Y%m%d
       create 0640 myapp myapp
       su myapp myapp
   }

``logrotate`` must run on a schedule for these rules to take effect. Adjust
the example retention period to the service's recovery, audit, and storage
requirements. The directives mean:

.. list-table:: Common logrotate directives
   :header-rows: 1
   :widths: 22 78

   * - Directive
     - Effect
   * - ``daily``
     - Rotate at most once per day when the scheduled ``logrotate`` run evaluates the file.
   * - ``rotate 90``
     - Keep up to 90 rotated files; this count is separate from the age limit.
   * - ``maxage 90``
     - Remove rotated files older than 90 days when the log is being rotated.
   * - ``compress``
     - Gzip rotated files to reduce storage use.
   * - ``delaycompress``
     - Wait until the next rotation before compressing the newest archive.
   * - ``dateext``
     - Add a date suffix to rotated filenames instead of using numeric suffixes.
   * - ``create 0640 myapp myapp``
     - Create the new active file with mode ``0640`` and the specified owner and group.
   * - ``su myapp myapp``
     - Perform rotation using the specified user and group; both must be able to access the log directory and file.

Preview a policy without changing files:

.. code-block:: bash

   sudo logrotate -d /etc/logrotate.d/myapp

For file logs, write a timestamp, severity, event name, and useful duration or
size fields. Keep credentials, access tokens, and unnecessary personal data
out of messages:

.. code-block:: text

   2026-11-30T02:00:00Z [INFO] event=backup_started database=appdb
   2026-11-30T02:00:14Z [INFO] event=backup_uploaded size_bytes=131072000 duration_seconds=14
   2026-11-30T02:05:00Z [ERROR] event=backup_failed stage=s3_upload exit_code=1

Useful inspection commands include:

.. code-block:: bash

   # Read recent lines or follow the active file
   tail -n 100 /var/log/myapp/backup/database.log
   tail -F /var/log/myapp/backup/database.log

   # Find errors in active and compressed logs
   grep -F '[ERROR]' /var/log/myapp/backup/database.log
   zgrep -F '[ERROR]' /var/log/myapp/backup/database.log-*.gz

   # Inspect journal entries for a service
   journalctl -u myapp-backup.service --since today

The journal is a good destination for scheduled backup processes because the
process can write to standard output and error while ``systemd-journald``
handles collection and retention. If a program keeps a file open while
``logrotate`` renames it, the program may continue writing to the archived
inode. Configure the program to reopen its log after rotation, for example
with a supported reload signal and a ``postrotate`` action. ``delaycompress``
only postpones compression by one rotation; it does not coordinate rotation
with a job that runs for a long time. Use ``copytruncate`` only when a writer
cannot reopen its file, because a small interval between copying and truncating
can lose log entries. For central collection and querying across hosts, see
:doc:`Monitoring, Logging, and Observability <../observability>`.

.. legacy-anchor:: q27-how-do-you-copy-files-securely-between-servers-scp-vs-rsync

Secure File Transfers with scp and rsync
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``scp`` (Secure Copy Protocol)**: Copies entire files and directories over an
  SSH tunnel. Ideal for quick one-off transfers of single files.
* **``rsync`` (Remote Sync)**: A differential transfer utility that compares
  source and destination checksums, transferring **only modified delta blocks**.
  Supports resuming interrupted transfers, progress meters, and preserving file
  attributes, ownership, and symbolic links.

.. code-block:: bash

   # Quick copy with scp
   scp -P 2222 archive.tar.gz admin@10.0.0.5:/var/backups/

   # Production sync with rsync: archive mode, verbose, compressed, with progress
   rsync -avzP -e "ssh -p 2222" /var/www/site/ admin@10.0.0.5:/var/www/site/

.. legacy-anchor:: q30-what-is-a-container-and-how-does-it-differ-from-a-virtual-machine

Containers and Virtual Machines Compared
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Virtual Machine (VM)**: Uses a hypervisor (such as KVM, Proxmox, ESXi) to
  virtualize physical hardware. Every VM runs a complete guest operating system,
  its own virtualized kernel, and dedicated virtual memory.
* **Container**: Lightweight, isolated user-space application runtime sharing the
  **host Linux kernel**. Isolation is achieved using kernel **namespaces**
  (PID, network, mount, IPC, UTS) and resource constraints are enforced using
  **cgroups** (limiting memory, CPU shares, block I/O).

.. code-block:: bash

   # Inspect active running containers
   docker ps

.. legacy-anchor:: domain-4-networking-sockets-security-firewalls

Networking, Sockets, and Firewalls
----------------------------------

.. legacy-anchor:: q12-how-do-you-check-listening-ports-in-linux-ss-vs-netstat

Listening Port Inspection with ss and netstat
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The modern standard is ``ss`` (socket statistics), which queries socket
information directly from kernel address spaces, making it significantly faster
than legacy ``netstat`` on systems with thousands of open connections:

.. code-block:: bash

   # Display listening (-l) TCP (-t) and UDP (-u) sockets with numeric ports (-n) and process names (-p)
   sudo ss -tulpn

   # Filter specifically for listening web server ports
   sudo ss -tulpn | grep ':80\|:443'

.. legacy-anchor:: q13-what-is-the-difference-between-tcp-and-udp

TCP and UDP Compared
~~~~~~~~~~~~~~~~~~~~

* **TCP (Transmission Control Protocol)**: Connection-oriented transport protocol
  that establishes a session via a 3-way handshake (SYN, SYN-ACK, ACK). Guarantees
  reliable, ordered packet delivery with flow control and automatic retransmission
  of dropped segments. Used for HTTP/HTTPS, SSH, and database connections.
* **UDP (User Datagram Protocol)**: Connectionless, lightweight transport
  protocol with no handshake, ordering, or delivery guarantees. Eliminates latency
  overhead, making it ideal for DNS queries, video streaming, and real-time VoIP.

.. legacy-anchor:: q15-what-is-the-purpose-of-etc-hosts

Static Hostname Resolution with /etc/hosts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``/etc/hosts`` is an operating-system-level static lookup table that maps IP
addresses directly to hostnames. When an application requests a hostname
resolution, the system resolver library (via ``/etc/nsswitch.conf``) consults
``/etc/hosts`` before querying external DNS servers.

.. code-block:: text

   # Sample /etc/hosts entries
   127.0.0.1      localhost
   10.10.100.5    db-primary.internal.corp

.. legacy-anchor:: q25-what-is-a-linux-firewall-and-how-is-it-managed

Linux Firewall Management
~~~~~~~~~~~~~~~~~~~~~~~~~

Linux firewalls operate in the kernel via the **Netfilter** packet-filtering
framework. Administrators control packet inspection rules using management tools:

* **``ufw`` (Uncomplicated Firewall)**: Standard on Ubuntu/Debian:
  ``sudo ufw status``, ``sudo ufw allow 22/tcp``.
* **``firewalld``**: Standard on RHEL/CentOS/Fedora using zones:
  ``sudo firewall-cmd --list-all``, ``sudo firewall-cmd --add-service=ssh --permanent``.
* **``nftables`` / ``iptables``**: Low-level packet-filtering table managers.

.. legacy-anchor:: q26-what-is-dns-and-how-do-you-troubleshoot-it-in-linux

DNS Resolution and Troubleshooting in Linux
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Domain Name System (DNS)** translates human-readable domain names
(``example.com``) into routable IP addresses (``93.184.216.34``). Linux systems
configure DNS resolvers in ``/etc/resolv.conf``.

.. code-block:: bash

   # Query DNS records using dig (DNS lookup utility)
   dig +short example.com A

   # Perform reverse DNS lookup
   dig -x 8.8.8.8

   # Basic resolution test
   nslookup example.com

.. legacy-anchor:: domain-5-user-management-environment-access-control

User Management, Environment, and Access Control
------------------------------------------------

.. legacy-anchor:: q5-what-is-selinux

SELinux Access Control
~~~~~~~~~~~~~~~~~~~~~~

**Security-Enhanced Linux (SELinux)** is a Linux kernel security module that
provides **Mandatory Access Control (MAC)** to supplement traditional
Discretionary Access Control (DAC: file owner/group permissions).

* **Mechanism**: Every process, file, directory, and socket is assigned a security
  context label (e.g., ``user:role:type:level``). The kernel enforces a strict
  policy: even if a process is running as ``root``, it can only access files
  explicitly matching its security type (e.g., an Apache process with type
  ``httpd_t`` cannot read ``/etc/shadow``).
* **Modes**: ``enforcing`` (blocks and logs violations), ``permissive`` (permits
  actions but logs violations for policy tuning), and ``disabled``. Inspect with
  ``sestatus``.

.. legacy-anchor:: q9-how-do-you-set-environment-variables-permanently

Persistent Environment Variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Per-User Configuration**: Add the export statement to the user's shell
  initialization script (``~/.bashrc`` or ``~/.bash_profile``):

  .. code-block:: bash

     echo 'export APP_ENV=production' >> ~/.bashrc
     source ~/.bashrc

* **System-Wide Configuration**: Define system variables across all users in
  ``/etc/environment`` (key=value pairs) or create a script in
  ``/etc/profile.d/app_env.sh``.

.. legacy-anchor:: q23-how-do-you-create-a-user-in-linux-useradd-vs-adduser

User Creation with useradd and adduser
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``useradd``**: Low-level native Linux binary available on all distributions.
  Flags must be passed explicitly to create a home directory and assign a shell:

  .. code-block:: bash

     sudo useradd -m -s /bin/bash -c "Developer Account" john

* **``adduser``**: High-level, interactive Perl script primarily found on Debian
  and Ubuntu that automatically creates home folders, prompts for passwords,
  and sets default shell configurations.

.. legacy-anchor:: q24-how-do-you-change-a-user-s-password

User Password Management
~~~~~~~~~~~~~~~~~~~~~~~~

Use the ``passwd`` utility, which updates the encrypted password hash in
``/etc/shadow``:

.. code-block:: bash

   # Change own password
   passwd

   # Change another user's password as root
   sudo passwd john

.. legacy-anchor:: q29-how-do-you-check-which-users-are-currently-logged-in

Active User Sessions
~~~~~~~~~~~~~~~~~~~~

* **``w``**: Shows logged-in users, active TTY terminals, source IP addresses,
  login times, and their currently executing process.
* **``who``**: Prints a clean list of logged-in usernames and terminal sessions.
* **``last``**: Reads the binary log file ``/var/log/wtmp`` to display historical
  login sessions and system reboots.

.. legacy-anchor:: domain-6-file-searching-compression-incident-triage

File Searching, Compression, and Incident Triage
------------------------------------------------

.. legacy-anchor:: q16-how-do-you-create-and-extract-compressed-archives

Compressed Archive Creation and Extraction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``tar`` (Tape Archive) paired with compression algorithms:

.. code-block:: bash

   # Create a gzip-compressed archive (.tar.gz or .tgz)
   tar -czf backup-data.tar.gz /var/www/data/

   # Extract a gzip-compressed archive into a specific target folder
   tar -xzf backup-data.tar.gz -C /opt/restore/

   # Create a high-compression bzip2 archive (.tar.bz2)
   tar -cjf backup-data.tar.bz2 /var/www/data/

   # View contents of an archive without extracting
   tar -tzf backup-data.tar.gz

.. legacy-anchor:: q17-what-is-the-difference-between-find-and-locate

File Searching with find and locate
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **``find``**: Real-time disk search. Traverses the live filesystem hierarchy,
  evaluating file names, sizes, permissions, or modification timestamps. Highly
  accurate but slower on massive storage volumes:

  .. code-block:: bash

     find /var/log -type f -name "*.log" -mtime -7

* **``locate``**: Queries a pre-built local indexed database (``/var/lib/mlocate/mlocate.db``).
  Returns results near-instantaneously, but fails to show recently created files
  unless the database is updated manually with ``sudo updatedb``.

Senior SRE Incident Triage Checklist
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use this diagnostic sequence to narrow down resource and service failures
before changing the system:

.. list-table::
   :widths: 20 25 55
   :header-rows: 1

   * - Triage Step
     - Diagnostic Command
     - Diagnostic Indicators
   * - **1. System Load**
     - ``uptime``
     - Compare 1, 5, and 15-minute load averages against total CPU core count.
   * - **2. Memory & Swap**
     - ``free -m``
     - Available RAM vs. active swap usage; identify memory starvation early.
   * - **3. Kernel Events**
     - ``dmesg -T | tail -n 50``
     - Out-Of-Memory (OOM) killer invocations, hardware I/O faults, driver errors.
   * - **4. CPU Bottlenecks**
     - ``vmstat 1 5``
     - Run-queue length (column ``r``) and high context switching (column ``cs``).
   * - **5. Disk Saturation**
     - ``iostat -xz 1 5``
     - Device saturation (``%util`` > 90%) and elevated read/write await latencies.
   * - **6. Sockets & Ports**
     - ``ss -tulpn``
     - Confirm daemon process is bound to the expected interface (``0.0.0.0`` vs ``127.0.0.1``).

For the complete 10-command SRE diagnostic runbook, correlation matrix, and triage
infographic, see :ref:`slow-server-10-commands` in
:doc:`Server Health Checks and Performance Triage <../server_health_checks>`.

Related Documentation
---------------------

* :doc:`Linux Command Reference <commands>`
* :doc:`Server Health Checks and Performance Triage <../server_health_checks>`
* :doc:`Linux System Administration <system_administration>`
* :doc:`Bash Scripting and Task Automation <bash_scripting>`
* :doc:`Rsync File Synchronization <rsync>`
* :doc:`Workstation Setup <workstation_setup>`
* :doc:`SSH and Network Device Management <../../networking/ssh>`
* :doc:`Ping vs. Curl Troubleshooting <../../networking/ping_vs_curl>`
