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

Common Linux Commands
---------------------

Show the operating system release information:

.. code-block:: bash

    cat /etc/os-release

List block devices, partitions, and mount points:

.. code-block:: bash

    lsblk

File and Directory Basics
~~~~~~~~~~~~~~~~~~~~~~~~~

Use these commands for everyday navigation and file management:

.. code-block:: bash

    pwd
    ls -la
    cd /path/to/directory
    cd ..
    cd ~
    cd /
    mkdir project
    touch notes.txt
    cp notes.txt notes-backup.txt
    mv notes-backup.txt archive-notes.txt
    rmdir empty-directory

``pwd`` prints the current directory. ``ls -la`` also shows hidden entries and
their details. In shell paths, ``.`` means the current directory, ``..`` means
its parent, and ``~`` expands to the current user's home directory. ``cd /``
moves to the filesystem root; ``cd ~`` moves to the user's home directory.

With the Perl-based ``rename`` utility, rename files using a regular
expression. The util-linux command with the same name uses different syntax:

.. code-block:: bash

    rename 's/\.txt$/\.log/' *.txt

View and filter file content. ``less`` lets you move through a file page by
page; press ``q`` to exit it:

.. code-block:: bash

    cat notes.txt
    less notes.txt
    head notes.txt
    tail notes.txt
    grep "pattern" notes.txt
    sort names.txt
    uniq sorted-names.txt
    wc notes.txt
    diff old.conf new.conf

Number lines in a file:

.. code-block:: bash

    nl example.txt

Shuffle lines in a file or select random entries:

.. code-block:: bash

    shuf list.txt

.. warning::

    ``rm`` permanently removes files unless the filesystem or backup system can
    recover them. Verify the path before running it.

.. code-block:: bash

    rm old-file.txt

Overwrite a file before removing it:

.. warning::

    This destroys the selected file. Overwriting does not guarantee erasure
    on SSDs, snapshots, journaled or copy-on-write filesystems, or backups.
    Use the storage system's documented sanitization procedure when required.

.. code-block:: bash

    shred -u filename

User and Group Management
~~~~~~~~~~~~~~~~~~~~~~~~~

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

To lock password authentication for a user (SSH keys may still work):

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


Permissions and Ownership
~~~~~~~~~~~~~~~~~~~~~~~~~

Linux checks file permissions for the file's **owner**, its **group**, and
**others**. ``ls -l`` displays the file type followed by these three sets of
permissions; for example, ``-rwxr-xr--`` means the owner can read, write, and
execute, the group can read and execute, and others can read.

The permission letters are ``r`` (read), ``w`` (write), and ``x`` (execute for
files, or search/traverse for directories). In numeric modes, read is ``4``,
write is ``2``, and execute is ``1``; add the values for the owner, group, and
others in that order. For example, ``640`` gives the owner read/write access,
the group read access, and others no access. Mode ``755`` gives the owner
read/write/execute access and gives the group and others read/execute access.

.. code-block:: bash

    ls -l app.conf
    chmod 640 app.conf
    chmod 755 deploy.sh
    chown appuser:appgroup app.conf
    chgrp appgroup shared-file.txt

Set only the access needed by the file's users and services. Avoid broad modes
such as ``777``; recursive permission changes can expose or break many files,
so inspect the target before using ``chmod -R``.

Process and System Checks
~~~~~~~~~~~~~~~~~~~~~~~~~

Use these commands to inspect running processes and disk usage:

.. code-block:: bash

    ps aux
    top
    df -h
    du -sh /var/log
    free -h
    uname -a

Show running processes as a tree structure:

.. code-block:: bash

    pstree

Monitor data transfer progress with a visual progress bar:

.. code-block:: bash

    pv bigfile.iso > /mnt/usb/bigfile.iso

Automatically terminate a command after a specified duration:

.. code-block:: bash

    timeout 10s ping google.com

Terminate a process by ID:

.. warning::

    Killing the wrong process can interrupt users or services. Check the PID
    and process name first with ``ps`` or ``top``.

.. code-block:: bash

    kill PROCESS_ID

Login History with ``last``
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``last`` reads recorded login and logout sessions from ``/var/log/wtmp`` and
shows the newest entries first. Each entry includes the user, terminal, login
time, and, when available, the remote host and session end time.

.. code-block:: bash

    last                 # Show recorded login sessions
    last -n 10           # Show the 10 most recent entries
    last username        # Show sessions for one user
    last reboot          # Show recorded system reboots

Use ``last -F username`` when you need full login and logout timestamps. The
history covers only records retained in ``wtmp``; an empty or missing log does
not prove that no one logged in.

Network and Remote Access
~~~~~~~~~~~~~~~~~~~~~~~~~

Common network and remote-copy checks:

.. code-block:: bash

    ip address
    ping example.com
    ssh user@example.com
    scp local-file.txt user@example.com:/tmp/
    rsync -av ./site/ user@example.com:/var/www/site/
    curl https://example.com
    wget https://example.com/file.tar.gz

APT Package Management
~~~~~~~~~~~~~~~~~~~~~~

On Debian and Ubuntu systems, ``apt`` manages packages from configured
repositories.

Search and inspect packages:

.. code-block:: bash

    apt search PACKAGE_NAME
    apt show PACKAGE_NAME

Update package metadata and install a package:

.. code-block:: bash

    sudo apt update
    sudo apt install PACKAGE_NAME

Remove packages:

.. warning::

    ``remove`` uninstalls a package, while ``purge`` also removes its package
    configuration files. Check the package name before continuing.

.. code-block:: bash

    sudo apt remove PACKAGE_NAME
    sudo apt purge PACKAGE_NAME

Upgrade installed packages:

.. warning::

    Package upgrades can restart services or change runtime behavior. Review
    planned changes before upgrading production servers.

.. code-block:: bash

    sudo apt upgrade
    sudo apt autoremove

Systemd Services
~~~~~~~~~~~~~~~~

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

Shell Shortcuts and Utilities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Open the default editor to edit the current command line:

.. code-block:: text

    Press Ctrl+x then e in terminal

Repeat the last command with sudo privileges:

.. code-block:: bash

    sudo !!

References
----------

* `GNU Coreutils manual: File permissions
  <https://www.gnu.org/software/coreutils/manual/html_node/File-permissions.html>`__
