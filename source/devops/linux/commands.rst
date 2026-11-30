.. _linux-command-reference:

Linux Command Reference
=======================

.. figure:: assets/linux-command-reference-topic-map.svg
   :alt: A Linux shell runs under a user and group identity. Permission checks control access to
         files and privileged operations. Commands inspect and modify filesystem paths; processes
         execute work and systemd manages service lifecycle. These responsibilities interact rather
         than forming a four-step stack.
   :align: center
   :width: 100%
   :class: topic-infographic

   Identity and permissions govern files, processes, and service administration.

Overview
--------

This guide provides a comprehensive reference for everyday Linux commands,
terminal navigation workflows, system administration tasks, and troubleshooting
patterns. It maps high-level operating system subsystems—such as the Virtual File
System (VFS), process scheduler, user identity model, network stack, and service
managers—to concrete, executable CLI commands.

.. _linux-essential-workflow:

Essential Daily Command Workflow
--------------------------------

.. figure:: assets/essential-linux-commands-workflow.svg
   :alt: Interactive daily command workflow across six stages: navigation and context, file operations, content search and filtering, permissions and security, service and process supervision, and archiving transfer.
   :align: center
   :width: 100%
   :class: topic-infographic

   Everyday terminal operations chain navigation, file modification, search, and supervision into cohesive pipelines.

Everyday developer and administrative work follows a continuous operational loop.
Rather than running in isolation, terminal commands chain together through UNIX
pipes (``|``), standard stream redirection (``>``, ``>>``, ``<``), and conditional
operators (``&&``, ``||``):

1. **Navigation and Context:** Establish the current location in the directory tree
   using ``pwd``, inspect file metadata and permissions with ``ls -la``, and move
   to the target workspace with ``cd``. Clear the terminal viewport with ``clear``
   when screen clutter impedes focus.
2. **File and Directory Creation:** Scaffold directories with ``mkdir -p``, initialize
   or touch files with ``touch``, duplicate templates with ``cp``, relocate or rename
   targets with ``mv``, and prune disposable artifacts with ``rm`` or ``rmdir``.
3. **Inspection and Search:** Search pattern matches across files and logs using
   ``grep``, traverse directory trees by metadata or size with ``find``, inspect file
   contents with ``cat`` or ``less``, and edit configuration in-place with ``nano``
   or ``vi``.
4. **Permissions and Access Control:** Ensure correct security modes with ``chmod``
   (e.g., ``755`` for scripts, ``644`` for configuration), assign user and group
   ownership with ``chown``, and elevate privileges with ``sudo`` strictly when
   administrative access is required.
5. **Process and Service Supervision:** Inspect running processes with ``ps aux`` or
   ``top``, monitor and control background daemons with ``systemctl``, and terminate
   hung or misbehaving processes with ``kill``. Check host resource health with
   ``uptime``, ``df -h``, and ``du -sh``.
6. **Archiving, Networking, and Synchronization:** Package deployment artifacts or
   backups with ``tar`` or ``zip``, verify network connectivity with ``ping``, query
   HTTP endpoints with ``curl`` or ``wget``, and synchronize assets across remote
   servers with ``scp`` or ``rsync`` over ``ssh``.

.. _linux-a-to-z-directory:

A-to-Z Essential Command Directory
----------------------------------

.. figure:: assets/linux-commands-a-to-z-taxonomy.svg
   :alt: Taxonomy of 55 essential Linux commands from A to Z organized into filesystem and storage, text and shell utilities, process and system state, and security, network, and package management.
   :align: center
   :width: 100%
   :class: topic-infographic

   The complete A-to-Z Linux command toolkit organized by operating system subsystem.

The following index provides an alphabetical reference for 55 essential Linux
utilities, their primary operational role, and modern recommended equivalents:

.. list-table:: A-to-Z Linux Command Directory
   :header-rows: 1
   :widths: 14 24 38 24

   * - Command
     - Subsystem Category
     - Primary Function
     - Recommended Practice
   * - ``adduser``
     - User Identity
     - Adds a new user account (interactive Perl wrapper on Debian/Ubuntu).
     - Prefer standard ``useradd -m`` for scripts.
   * - ``alias``
     - Shell Environment
     - Defines command shortcuts and default flag presets.
     - Persist in ``~/.bashrc`` or ``~/.zshrc``.
   * - ``apt-get``
     - Package Management
     - Low-level package manager CLI for Debian and Ubuntu.
     - Prefer user-friendly ``apt`` on modern distros.
   * - ``cat``
     - Text Processing
     - Concatenates and prints file contents to standard output.
     - Use ``less`` for paginated viewing of long files.
   * - ``cd``
     - Navigation
     - Changes the current working directory.
     - Use ``cd -`` to return to the previous path.
   * - ``chmod``
     - Security & Permissions
     - Modifies file and directory access permission bits.
     - Apply least-privilege numeric (e.g. 755, 640) modes.
   * - ``chown``
     - Security & Permissions
     - Changes the user owner and group owner of a file or directory.
     - Use ``chown user:group target`` syntax.
   * - ``clear``
     - Shell Environment
     - Clears the terminal screen buffer viewport.
     - Shortcut: press ``Ctrl+L``.
   * - ``cp``
     - File Operations
     - Copies files and directory trees.
     - Use ``-a`` to preserve timestamps and permissions.
   * - ``curl``
     - Networking
     - Transfers data to or from servers over HTTP, HTTPS, FTP, etc.
     - Standard for API debugging and automated fetches.
   * - ``df``
     - Filesystem & Storage
     - Reports filesystem disk space usage by mount point.
     - Use ``df -hT`` for human-readable output and FS types.
   * - ``du``
     - Filesystem & Storage
     - Estimates disk space consumed by files and directories.
     - Use ``du -sh * | sort -h`` to locate large directories.
   * - ``find``
     - Search & Indexing
     - Recursively searches directory hierarchies by attributes.
     - Combine with ``-exec`` or ``-delete`` cautiously.
   * - ``grep``
     - Text Processing
     - Searches for text patterns using regular expressions.
     - Use ``grep -rn "pattern" .`` for recursive line searches.
   * - ``groupadd``
     - User Identity
     - Creates a new user security group in ``/etc/group``.
     - Specify explicit GID with ``-g`` if required.
   * - ``groupdel``
     - User Identity
     - Deletes an existing user group.
     - Cannot remove a user's primary group while user exists.
   * - ``history``
     - Shell Environment
     - Displays the recorded shell command history list.
     - Use ``!n`` to re-run line, or ``Ctrl+R`` for reverse search.
   * - ``hostname``
     - System Administration
     - Displays or temporarily sets the system network host name.
     - Prefer ``hostnamectl`` on systemd systems.
   * - ``ifconfig``
     - Networking
     - Configures and displays network interface parameters (legacy).
     - Deprecated; use ``ip addr`` and ``ip link`` instead.
   * - ``kill``
     - Process Supervision
     - Sends POSIX termination or control signals to process IDs (PID).
     - Default is ``SIGTERM`` (15); use ``SIGKILL`` (9) as last resort.
   * - ``locate``
     - Search & Indexing
     - Searches prebuilt database for file paths rapidly.
     - Update index with ``sudo updatedb`` before querying.
   * - ``ls``
     - Navigation
     - Lists files, directories, and filesystem metadata.
     - Use ``ls -la`` for hidden files and long permissions format.
   * - ``man``
     - Documentation
     - Formats and displays system manual pages.
     - Search keywords across manuals with ``man -k keyword``.
   * - ``mkdir``
     - File Operations
     - Creates new filesystem directories.
     - Use ``-p`` to create parent directories without error.
   * - ``mv``
     - File Operations
     - Moves or renames files and directories.
     - Overwrites destination without prompt unless ``-i`` is set.
   * - ``nano``
     - Text Editors
     - Terminal text editor with modeless, onscreen key guides.
     - Save with ``Ctrl+O``, exit with ``Ctrl+X``.
   * - ``passwd``
     - User Identity
     - Updates a user's authentication password tokens.
     - Administrative password changes require ``sudo passwd user``.
   * - ``ping``
     - Networking
     - Sends ICMP Echo Request packets to test host reachability and RTT.
     - Limit probe count in scripts using ``ping -c 4 host``.
   * - ``ps``
     - Process Supervision
     - Reports a snapshot of the current processes running on the host.
     - Standard diagnostic invocation: ``ps aux`` or ``ps -ef``.
   * - ``pwd``
     - Navigation
     - Prints the absolute path of the current working directory.
     - Use ``pwd -P`` to resolve symbolic links physically.
   * - ``reboot``
     - Power & Boot
     - Restarts the operating system cleanly.
     - Equivalent to ``shutdown -r now`` or ``systemctl reboot``.
   * - ``rm``
     - File Operations
     - Removes files or directory trees permanently.
     - Irreversible; verify path before passing ``-rf``.
   * - ``rmdir``
     - File Operations
     - Removes empty directories.
     - Safe alternative to ``rm``; fails if directory holds files.
   * - ``rpm``
     - Package Management
     - Low-level package manager for Red Hat/CentOS/Fedora systems.
     - Use ``rpm -qa`` to query; prefer ``dnf`` for dependency resolution.
   * - ``rsync``
     - Networking & Transfer
     - Synchronizes files locally or remotely using delta algorithms.
     - Use ``rsync -avz --progress source/ destination/``.
   * - ``scp``
     - Networking & Transfer
     - Securely copies files between network hosts over SSH.
     - Modern alternative: use ``rsync`` for resume capability.
   * - ``service``
     - Service Management
     - Legacy SysV init script service manager.
     - Compatibility wrapper; prefer native ``systemctl``.
   * - ``shutdown``
     - Power & Boot
     - Schedules system power-off, halt, or reboot with timer broadcasts.
     - Cancel pending shutdown using ``shutdown -c``.
   * - ``ssh``
     - Networking & Security
     - Connects to remote machines securely via SSH protocol.
     - Use public-key authentication: ``ssh -i ~/.ssh/key user@host``.
   * - ``sudo``
     - Security & Privilege
     - Executes a command with the privileges of the root superuser.
     - Configured safely via ``visudo`` in ``/etc/sudoers``.
   * - ``systemctl``
     - Service Management
     - Controls the systemd system and service manager.
     - Standard on modern Linux (Ubuntu, Debian, RHEL, Arch).
   * - ``tar``
     - Archiving
     - Stores multiple files in an archive and handles compression.
     - Create gzip archive: ``tar -czvf archive.tar.gz /path``.
   * - ``top``
     - Process Supervision
     - Real-time interactive display of process and CPU/memory activity.
     - Press ``q`` to exit, ``M`` to sort by RAM, ``P`` for CPU.
   * - ``truncate``
     - File Operations
     - Sets a file to a specified size, including zero.
     - Setting size to zero permanently removes the file's contents.
   * - ``touch``
     - File Operations
     - Updates access/modification times or creates empty files.
     - Creates nonexistent file without writing content.
   * - ``umount``
     - Filesystem & Storage
     - Unmounts mounted filesystems and block devices cleanly.
     - Use ``umount -l`` (lazy) if target device reports busy.
   * - ``uname``
     - System Administration
     - Prints system, kernel version, and CPU architecture information.
     - Use ``uname -r`` for kernel version, ``uname -a`` for full info.
   * - ``unzip``
     - Archiving
     - Extracts compressed files from a PKZIP (``.zip``) archive.
     - Test archive without extracting using ``unzip -t archive.zip``.
   * - ``uptime``
     - System Administration
     - Reports system running duration, active users, and load averages.
     - Displays 1, 5, and 15 minute average run queue lengths.
   * - ``userdel``
     - User Identity
     - Deletes a user account from the system.
     - Use ``-r`` to delete associated home directory and mail spool.
   * - ``vi``
     - Text Editors
     - Standard modal POSIX visual text editor (or symbolic link to Vim).
     - Save and exit with ``:wq``; exit without saving with ``:q!``.
   * - ``wget``
     - Networking
     - Non-interactive network downloader for HTTP, HTTPS, and FTP.
     - Supports recursive mirroring (``-m``) and background downloads.
   * - ``whoami``
     - User Identity
     - Prints the effective user ID of the current shell session.
     - Compare with ``id`` for numeric UID, GID, and group lists.
   * - ``yum``
     - Package Management
     - High-level package manager for RHEL/CentOS 7 and older.
     - Superseded by ``dnf`` in RHEL 8+, Fedora, and Rocky Linux.
   * - ``zip``
     - Archiving
     - Packages and compresses files into standard ``.zip`` archives.
     - Use ``zip -r archive.zip directory/`` for recursive packaging.

File and Directory Basics
-------------------------

Use these commands for everyday navigation, creation, and filesystem inspection:

.. code-block:: bash

    pwd
    ls -la
    cd /path/to/directory
    cd ..
    cd ~
    cd -
    mkdir -p project/src
    touch notes.txt
    cp notes.txt notes-backup.txt
    mv notes-backup.txt archive-notes.txt
    rmdir empty-directory
    clear

``pwd`` prints the absolute current working directory. ``ls -la`` displays hidden
entries (prefixed with ``.``), permissions, owner, group, file sizes in bytes, and
timestamps. In shell paths:

* ``.`` refers to the current directory.
* ``..`` refers to the parent directory.
* ``~`` expands to the current user's home directory (e.g. ``/home/username``).
* ``cd -`` returns to the previous working directory.
* ``clear`` flushes the terminal screen buffer.

Directory and File Removal Safety
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. warning::

    ``rm`` permanently deletes files without moving them to a trash bin. When run
    with recursive (``-r``) and force (``-f``) options, recovery is impossible
    unless filesystem snapshots or offsite backups exist. Always verify the target
    path before execution.

.. code-block:: bash

    # Remove a single file safely with interactive prompt
    rm -i old-file.txt

    # Remove a directory tree
    rm -rf build/

    # Remove an empty directory safely (fails if files exist inside)
    rmdir empty-folder/

For file renaming, the Perl-based ``rename`` utility uses regular expression syntax:

.. code-block:: bash

    rename 's/\.txt$/\.log/' *.txt

View and filter file content:

.. code-block:: bash

    cat notes.txt
    less notes.txt
    head -n 20 notes.txt
    tail -n 20 notes.txt
    tail -f /var/log/syslog
    sort names.txt
    uniq sorted-names.txt
    wc -l notes.txt
    diff old.conf new.conf

``less`` allows paginated scrolling through large files; press ``/`` to search,
``n`` to find the next match, and ``q`` to exit. ``tail -f`` streams new log
lines to standard output in real time.

Empty a file while keeping the same file path:

.. warning::

    This permanently removes the file's contents. Verify the path and keep a
    recoverable copy before running it; it does not securely erase old data.

.. code-block:: bash

    truncate -s 0 pmis_db_backup_script.sh

The command sets the file's size to zero. If used on a backup script, the script
will contain no commands afterward.

Overwrite and shred sensitive files:

.. warning::

    Overwriting does not guarantee complete erasure on modern solid-state drives (SSDs),
    wear-leveling flash media, copy-on-write filesystems (ZFS, Btrfs), or storage
    snapshots. Follow hardware-level secure erase or encryption disposal standards.

.. code-block:: bash

    shred -u -z -n 3 sensitive-token.key

File Search and Hierarchy Indexing
----------------------------------

Linux provides two distinct search paradigms: real-time filesystem tree traversal
(``find``) and pre-indexed database lookups (``locate``).

Real-Time Search with ``find``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``find`` traverses the filesystem hierarchy in real time, filtering objects by
name, type, modification time, size, and ownership:

.. code-block:: bash

    # Find files ending in .conf inside /etc
    find /etc -type f -name "*.conf"

    # Case-insensitive search for images
    find . -type f -iname "*.png"

    # Find files modified within the last 24 hours
    find /var/log -type f -mtime -1

    # Find files larger than 100 Megabytes
    find /var -type f -size +100M

    # Find all empty directories
    find . -type d -empty

    # Execute a command on every matching file
    find /var/log -type f -name "*.old" -exec rm -f {} +

In the ``-exec`` syntax, ``{}`` represents the matching pathname, and ``+`` aggregates
arguments to run the target binary with multiple files at once, minimizing process
fork overhead.

Fast Indexed Lookup with ``locate``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``locate`` searches a precompiled database (typically ``/var/lib/mlocate/mlocate.db``
or ``plocate.db``), returning instantaneous results across the entire filesystem:

.. code-block:: bash

    # Update the file indexing database (requires administrative access)
    sudo updatedb

    # Search for files matching keyword
    locate nginx.conf

    # Case-insensitive search limited to 10 results
    locate -i -n 10 "docker-compose"

Use ``find`` when searching for recently created files or filtering by dynamic
attributes (size, permissions, timestamps); use ``locate`` for instant path lookups
of stable system files.

Terminal Text Editors: ``nano`` and ``vi``
------------------------------------------

Editing files directly in the terminal is essential when configuring servers,
modifying environment variables, and editing shell scripts.

Beginner-Friendly Modeless Editing: ``nano``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``nano`` is modeless; typing immediately inserts text. Common control shortcuts
are displayed at the bottom of the screen:

.. code-block:: bash

    nano /etc/nginx/nginx.conf

* ``Ctrl+O``: Write out (save) the file.
* ``Ctrl+X``: Exit the editor (prompts to save changes if modified).
* ``Ctrl+W``: Search for text string.
* ``Ctrl+K``: Cut current line to clipboard buffer.
* ``Ctrl+U``: Uncut (paste) copied line at cursor position.
* ``Ctrl+_``: Jump to line and column number.

Standard POSIX Modal Editing: ``vi`` / ``vim``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``vi`` (or ``vim``) is available on virtually every POSIX and Linux installation.
It operates in distinct modes:

.. code-block:: bash

    vi deploy.sh

* **Command Mode (Default):** Navigation and editing commands. Return here anytime
  by pressing ``Esc``.
* **Insert Mode:** Type text into the file. Enter by pressing ``i`` (insert before
  cursor), ``a`` (append after cursor), or ``o`` (open new line below).
* **Command-Line (Ex) Mode:** File operations. Enter by typing ``:`` in Command Mode.

Essential ``vi`` command sequences:

.. list-table:: Essential Vi Commands
   :header-rows: 1
   :widths: 20 80

   * - Keystroke
     - Action
   * - ``Esc``
     - Returns to Command Mode from any state.
   * - ``i``
     - Switches to Insert Mode at current cursor position.
   * - ``h``, ``j``, ``k``, ``l``
     - Cursor movement: left, down, up, right.
   * - ``dd``
     - Deletes (cuts) the current line.
   * - ``yy``
     - Yanks (copies) the current line into buffer.
   * - ``p``
     - Pastes copied or cut text below the cursor line.
   * - ``/pattern``
     - Searches forward for pattern; press ``n`` for next, ``N`` for previous.
   * - ``:w``
     - Writes (saves) changes to disk.
   * - ``:q``
     - Quits editor (fails if unsaved changes exist).
   * - ``:wq`` or ``ZZ``
     - Saves changes and exits.
   * - ``:q!``
     - Discards all changes and forces exit.

Shell Environment: ``alias``, ``history``, and Shortcuts
--------------------------------------------------------

Command Shortcuts with ``alias``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``alias`` utility defines custom shorthand commands for repetitive commands
and default safety flags:

.. code-block:: bash

    # View all currently defined aliases
    alias

    # Define temporary shortcuts
    alias ll='ls -alF'
    alias gs='git status'
    alias rm='rm -i'

    # Remove an existing alias
    unalias ll

To persist aliases across reboot and shell sessions, append them to the shell
configuration file:

.. code-block:: bash

    echo "alias ll='ls -alF'" >> ~/.bashrc
    source ~/.bashrc

Command History Inspection
~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``history`` command reads and displays previous commands executed in the current
or previous shell sessions:

.. code-block:: bash

    # Display last 20 commands
    history 20

    # Execute line number 42 from history
    !42

    # Execute the most recent command starting with "docker"
    !docker

    # Execute the previous command with elevated sudo privilege
    sudo !!

    # Clear shell session history buffer
    history -c

Pressing ``Ctrl+R`` in Bash or Zsh opens interactive reverse history search. Type
any fragment of a previous command and press ``Enter`` to execute or ``Tab`` to edit.

Manual Pages with ``man``
~~~~~~~~~~~~~~~~~~~~~~~~~

``man`` displays formatted manual documentation for commands, system calls, and
configuration formats:

.. code-block:: bash

    # View manual for a command
    man grep

    # Search manuals by keyword (equivalent to apropos)
    man -k "firewall"

    # View manual from a specific section (e.g. section 5 for configuration files)
    man 5 crontab

Manual sections standard:
* **Section 1:** General user commands (e.g., ``ls``, ``grep``).
* **Section 2:** Linux kernel system calls (e.g., ``open``, ``fork``).
* **Section 3:** C library functions (e.g., ``printf``, ``malloc``).
* **Section 4:** Special device files (e.g., ``/dev/null``).
* **Section 5:** File formats and configuration conventions (e.g., ``/etc/fstab``).
* **Section 8:** System administration commands and daemons (e.g., ``iptables``, ``mount``).

Archiving and Compression: ``tar`` and ``zip``
----------------------------------------------

Tape Archives with ``tar``
~~~~~~~~~~~~~~~~~~~~~~~~~~

``tar`` bundles multiple files and directories into a single archive file, optionally
compressing the archive stream using gzip (``.tar.gz`` or ``.tgz``) or bzip2 (``.tar.bz2``):

.. code-block:: bash

    # Create a gzipped archive (-c: create, -z: gzip, -v: verbose, -f: file)
    tar -czvf backup.tar.gz /home/user/projects/

    # Extract an archive to the current directory (-x: extract)
    tar -xzvf backup.tar.gz

    # Extract an archive into a specific target destination
    tar -xzvf backup.tar.gz -C /srv/deployments/

    # List archive contents without extracting (-t: list)
    tar -tzvf backup.tar.gz

Cross-Platform Compression with ``zip`` and ``unzip``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For Windows cross-platform compatibility, use standard ``zip`` and ``unzip``:

.. code-block:: bash

    # Compress a directory recursively (-r)
    zip -r bundle.zip ./source-code/

    # Create an encrypted password-protected zip
    zip -e -r secure.zip ./confidential/

    # Test archive integrity and list files without extraction
    unzip -t bundle.zip
    unzip -l bundle.zip

    # Extract files into a target directory
    unzip bundle.zip -d /tmp/extracted/

Filesystem Storage, Inodes, and Mounts
--------------------------------------

Inspect disk capacity and directory consumption:

.. code-block:: bash

    # Filesystem disk space usage in human-readable units and filesystem type
    df -hT

    # Inode utilization (filesystems can exhaust inodes even when free bytes remain)
    df -i

    # Directory usage estimate for immediate subdirectories, sorted by size
    du -sh /var/* | sort -h

Mounting and Unmounting Filesystems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``mount`` command attaches block storage devices (partitions, USB media, ISO
images, NFS network shares) to a directory mount point in the VFS:

.. code-block:: bash

    # Mount a device partition to a directory
    sudo mount /dev/sdb1 /mnt/data

    # Mount a read-only ISO image via loopback device
    sudo mount -o loop ubuntu.iso /mnt/iso

    # Unmount a filesystem cleanly
    sudo umount /mnt/data

Handling Busy Mount Points
^^^^^^^^^^^^^^^^^^^^^^^^^^

If a device cannot be unmounted due to active processes holding open file descriptors:

.. code-block:: bash

    # Identify processes preventing unmount
    sudo fuser -vm /mnt/data
    sudo lsof +f -- /mnt/data

    # Lazy unmount (detaches immediately from tree, cleans up references once closed)
    sudo umount -l /mnt/data

User and Group Management
-------------------------

Linux access models bind processes and files to numeric User IDs (UID) and Group
IDs (GID).

Creating and Modifying Accounts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Standard POSIX user creation with home directory (-m) and bash shell (-s)
    sudo useradd -m -s /bin/bash appuser

    # Interactive account creation on Debian/Ubuntu (creates home and prompts for password)
    sudo adduser appuser

    # Create a secondary group
    sudo groupadd developers

    # Append user to supplementary group (-aG) without replacing existing groups
    sudo usermod -aG developers appuser

    # Delete a group
    sudo groupdel developers

Managing Passwords and Identity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Set or change a user's password
    sudo passwd appuser

    # Lock a user account password (prohibits password logins; SSH keys still work)
    sudo passwd -l appuser

    # Unlock a user account
    sudo passwd -u appuser

    # Check effective user name of current session
    whoami

    # Display numeric UID, GID, and supplementary group memberships
    id

Deleting User Accounts
~~~~~~~~~~~~~~~~~~~~~~

.. warning::

    Deleting a user removes their login credentials immediately. Using ``-r``
    permanently deletes their home directory and local mail spool. Files owned by
    the deleted UID outside their home directory become orphaned.

.. code-block:: bash

    # Delete user account and purge home directory
    sudo userdel -r appuser

Permissions and Ownership
-------------------------

Linux evaluates permissions for three tiers: **owner (u)**, **group (g)**, and
**others (o)**. Permissions are read (``r`` = 4), write (``w`` = 2), and execute (``x`` = 1):

.. code-block:: bash

    # Octal notation: 755 (rwxr-xr-x) - Owner full, Group/Others read and execute
    chmod 755 run.sh

    # Octal notation: 640 (rw-r-----) - Owner read/write, Group read, Others none
    chmod 640 app.conf

    # Symbolic notation: add execute permissions for owner
    chmod u+x deploy.sh

    # Symbolic notation: remove write permissions for group and others
    chmod go-w shared.txt

    # Change user ownership
    sudo chown appuser app.conf

    # Change user and group ownership simultaneously
    sudo chown appuser:developers /srv/app/

    # Change group ownership only
    sudo chgrp developers /srv/app/shared/

Process Supervision and System Health
-------------------------------------

Process Inspection
~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Standard snapshot of all running processes with user and resource details
    ps aux

    # Filter running processes by name using grep
    ps aux | grep nginx

    # Display hierarchical process tree
    pstree -p

    # Interactive real-time process viewer
    top

Terminating Processes with ``kill``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Processes handle POSIX signals sent via ``kill``:

.. list-table:: Common POSIX Signals
   :header-rows: 1
   :widths: 15 15 70

   * - Signal
     - Number
     - Behavior
   * - ``SIGHUP``
     - 1
     - Hangup signal. Daemons reload configuration without dropping connections.
   * - ``SIGINT``
     - 2
     - Interrupt signal. Equivalent to pressing ``Ctrl+C`` in terminal.
   * - ``SIGTERM``
     - 15
     - Graceful termination. Allows the process to save state and clean up resources.
   * - ``SIGKILL``
     - 9
     - Immediate uncatchable kill by the kernel. Process cannot clean up memory or locks.

.. warning::

    Never use ``kill -9`` (SIGKILL) as a first resort. It prevents applications from
    committing transactions, cleaning temporary files, or releasing network sockets.
    Always send ``SIGTERM`` first and allow time for graceful exit.

.. code-block:: bash

    # Graceful shutdown (SIGTERM)
    kill 2841
    kill -15 2841

    # Force kill if unresponsive (SIGKILL)
    kill -9 2841

    # Kill processes by exact name
    killall nginx

System Health and Load Averages
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Inspect system operating duration and CPU run queue metrics:

.. code-block:: bash

    # Display uptime and 1, 5, 15 minute load averages
    uptime

    # Inspect kernel release and processor architecture
    uname -a
    uname -r

    # View available memory and swap utilization
    free -h

Load averages represent the average number of threads in a runnable state (using CPU
or waiting for CPU) or uninterruptible sleep state (waiting for disk I/O) over 1,
5, and 15 minutes. On a 4-core CPU, a load average of 4.0 indicates 100% capacity;
values above 4.0 indicate processes are queuing. For the structured three-phase
diagnostic triage across CPU, memory, storage I/O, network, and system logs, see
:ref:`slow-server-10-commands` in :doc:`Server Health Checks and Performance Triage <../server_health_checks>`.

System Hostname Management
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Display current network hostname
    hostname

    # Modern systemd hostname management (static, transient, and pretty names)
    sudo hostnamectl set-hostname prod-api-01.example.com
    hostnamectl status

System Power Lifecycle: ``reboot`` and ``shutdown``
---------------------------------------------------

.. warning::

    Rebooting or shutting down terminates all active user sessions and background
    services immediately. Always alert connected users before cycling production
    nodes.

.. code-block:: bash

    # Immediate clean reboot
    sudo reboot

    # Immediate shutdown and power off
    sudo shutdown -h now

    # Schedule shutdown in 15 minutes with broadcast message to logged-in users
    sudo shutdown -h +15 "Server entering maintenance window. Save work."

    # Cancel a scheduled pending shutdown
    sudo shutdown -c

Network Operations and Remote Connectivity
------------------------------------------

Modern Network Interface Control: ``ip`` vs ``ifconfig``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. note::

    The legacy ``ifconfig`` command (from the ``net-tools`` package) is deprecated
    because it cannot represent secondary addresses, routing tables, and policy
    routing cleanly. Modern systems use ``iproute2`` (the ``ip`` command).

.. code-block:: bash

    # Display all network interfaces and assigned IP addresses
    ip addr show

    # Display layer-2 link status and MAC addresses
    ip link show

    # Display IP routing table
    ip route show

    # Legacy interface check (for older systems)
    ifconfig

Network Diagnostics and Testing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Test network reachability and round-trip time (RTT)
    ping -c 4 8.8.8.8

    # Query HTTP endpoint headers with curl
    curl -I https://api.example.com/health

    # Download file and follow HTTP redirects
    curl -O -L https://example.com/release.tar.gz

    # Download file in background using wget
    wget -c https://example.com/huge-file.iso

Remote Access and File Transfer: ``ssh``, ``scp``, and ``rsync``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

    # Remote terminal session via SSH
    ssh user@remote.example.com

    # Secure file copy over SSH
    scp deploy.tar.gz user@remote.example.com:/tmp/

    # Delta synchronization (transfers only modified file blocks with compression)
    rsync -avz --progress ./dist/ user@remote.example.com:/var/www/site/

Package Management Ecosystems
-----------------------------

Debian and Ubuntu: ``apt`` and ``apt-get``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``apt`` is the high-level front-end for everyday interactive management, while
``apt-get`` serves low-level automation scripts:

.. code-block:: bash

    # Update local repository package metadata index
    sudo apt update

    # Search and inspect package metadata
    apt search nginx
    apt show nginx

    # Install packages
    sudo apt install -y nginx htop

    # Remove package while preserving configuration files
    sudo apt remove nginx

    # Remove package and purge all configuration files
    sudo apt purge nginx

    # Upgrade all installed packages to latest versions
    sudo apt upgrade -y

    # Remove unused orphaned dependencies
    sudo apt autoremove -y

Red Hat, Rocky Linux, and CentOS: ``dnf``, ``yum``, and ``rpm``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

RPM-based distributions utilize low-level ``rpm`` packages managed by ``dnf`` (or
legacy ``yum``):

.. code-block:: bash

    # Search and install package with DNF
    sudo dnf search nginx
    sudo dnf install -y nginx

    # Update all system packages
    sudo dnf upgrade -y

    # Legacy YUM command (CentOS 7 and older)
    sudo yum install -y nginx

    # Query installed RPM packages
    rpm -qa | grep nginx

    # Query package information for a specific file
    rpm -qf /etc/nginx/nginx.conf

    # Install a local RPM package file directly
    sudo rpm -ivh package-name.rpm

Service Supervision: ``systemctl`` vs ``service``
-------------------------------------------------

Systemd is the standard init system and service manager on all major enterprise
Linux distributions. The legacy ``service`` command exists as a backward-compatibility
shim that translates requests into ``systemctl``:

.. code-block:: bash

    # Check active status of a service daemon
    systemctl status nginx

    # Start, stop, or restart a service
    sudo systemctl start nginx
    sudo systemctl stop nginx
    sudo systemctl restart nginx

    # Reload service configuration without dropping connections
    sudo systemctl reload nginx

    # Enable service to start automatically at boot
    sudo systemctl enable nginx

    # Disable service from boot launch
    sudo systemctl disable nginx

    # Legacy SysV init syntax
    sudo service nginx status
    sudo service nginx restart

Common Systemd Services
~~~~~~~~~~~~~~~~~~~~~~~

* ``systemd-journald``: Collects and stores structured system and kernel log events.
* ``systemd-resolved``: Provides local DNS name resolution and caching stub resolver.
* ``systemd-networkd``: Manages network device configurations and link states.
* ``systemd-timesyncd``: Synchronizes host clock via Network Time Protocol (NTP).
* ``systemd-logind``: Manages user login sessions, power state, and terminal allocation.
* ``systemd-udevd``: Manages hardware device nodes dynamically under ``/dev``.

References
----------

* `GNU Coreutils Manual <https://www.gnu.org/software/coreutils/manual/>`__
* `Linux Filesystem Hierarchy Standard (FHS 3.0) <https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html>`__
* `systemd Documentation and Manuals <https://systemd.io/>`__
* `iproute2 Documentation <https://wiki.linuxfoundation.org/networking/iproute2>`__
