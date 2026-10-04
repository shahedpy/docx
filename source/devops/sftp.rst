===========
SFTP Backup
===========

Step 1 — Create backup users
----------------------------

For each client:

.. code-block:: bash

    sudo useradd -m -s /usr/sbin/nologin client1
    sudo passwd -l client1

Password locking disables password login. Some SSH/PAM policies reject locked
accounts entirely; verify public-key login with the host policy before rollout.

Repeat for each client.

Step 2 — Create standardized directory layout
---------------------------------------------

.. figure:: assets/sftp-backup-topic-map.svg
   :alt: An SSH-key-authenticated backup client reaches sshd. A Match block forces internal-sftp and
         disables shell and forwarding access. The account is confined to /backup/client, owned by
         root. The nested data directory is owned by the client and is the upload destination.
   :align: center
   :width: 100%
   :class: topic-infographic

   The chroot root is owned by root; only its data directory is writable.

.. code-block:: bash

    sudo mkdir -p /backup
    sudo chown root:root /backup
    sudo chmod 755 /backup

Create per-client structure:

.. code-block:: bash

    sudo mkdir -p /backup/client1/data
    sudo mkdir -p /backup/client2/data

Fix ownership:

.. code-block:: bash

    sudo chown root:root /backup/client1
    sudo chown client1:client1 /backup/client1/data

    sudo chmod 755 /backup/client1

    sudo chown root:root /backup/client2
    sudo chown client2:client2 /backup/client2/data
    sudo chmod 755 /backup/client2
    sudo chmod 700 /backup/client1/data /backup/client2/data

Step 3 — Add SSH keys
---------------------

Create SSH directory

.. code-block:: bash

    sudo mkdir -p /home/client1/.ssh
    sudo mkdir -p /home/client2/.ssh

Add your public key

.. code-block:: bash

    sudo nano /home/client1/.ssh/authorized_keys
    sudo nano /home/client2/.ssh/authorized_keys

Set permissions

.. code-block:: bash

    sudo chown -R client1:client1 /home/client1/.ssh
    sudo chown -R client2:client2 /home/client2/.ssh
    sudo chmod 700 /home/client1/.ssh
    sudo chmod 700 /home/client2/.ssh
    sudo chmod 600 /home/client1/.ssh/authorized_keys
    sudo chmod 600 /home/client2/.ssh/authorized_keys

Step 4 — Configure SFTP
-----------------------

Edit SSH config:

.. code-block:: bash

    sudo nano /etc/ssh/sshd_config

Add at the end. ``DisableForwarding`` blocks all SSH forwarding types:

.. code-block:: text

    Match User client1
        ChrootDirectory /backup/client1
        ForceCommand internal-sftp
        DisableForwarding yes
        AllowTcpForwarding no
        X11Forwarding no
        PermitTTY no
        PasswordAuthentication no
        KbdInteractiveAuthentication no

    Match User client2
        ChrootDirectory /backup/client2
        ForceCommand internal-sftp
        DisableForwarding yes
        AllowTcpForwarding no
        X11Forwarding no
        PermitTTY no
        PasswordAuthentication no
        KbdInteractiveAuthentication no

Validate the configuration before reloading SSH. Keep the current admin
session open until a second connection succeeds. The service is usually
``sshd`` on RHEL-family systems and ``ssh`` on Ubuntu:

.. code-block:: bash

    sudo sshd -t
    sudo systemctl reload sshd

Configure ``~/.ssh/config`` on the client. Verify the server host-key
fingerprint through a trusted channel and add its verified key to
``~/.ssh/known_hosts`` before connecting:

.. code-block:: text

    Host backup-client1
        HostName YOUR_SERVER_IP
        User client1
        IdentityFile ~/.ssh/id_ed25519_backup
        IdentitiesOnly yes
        PasswordAuthentication no
        KbdInteractiveAuthentication no
        StrictHostKeyChecking yes

Step 5 — Test connection
------------------------

Test SFTP connection:

.. code-block:: bash

    sftp backup-client1

Inside SFTP, upload to ``/data`` and download the same file to verify it. The
chroot root must reject uploads. Check that ``ssh backup-client1`` cannot start
a shell and that the server logs contain no chroot permission errors.

Useful SFTP commands:
---------------------

- ``ls``: List files in the current directory.
- ``cd``: Change directory.
- ``put``: Upload a file to the server.
- ``get``: Download a file from the server.
- ``exit``: Close the SFTP session.
- ``help``: Display available commands.
- ``help [command]``: Display help for a specific command.
- ``?``: Display help for all commands.
- ``? [command]``: Display help for a specific command.
- ``pwd``: Print the current directory on the server.
- ``mkdir``: Create a new directory on the server.
- ``rmdir``: Remove a directory on the server.
- ``rm``: Delete a file on the server.
- ``rename``: Rename a file on the server.
- ``chmod``: Change file permissions on the server.
- ``chown``: Change file ownership on the server.
- ``chgrp``: Change file group ownership on the server.
- ``ln``: Create a symbolic link on the server.
- ``df``: Display disk space usage on the server.
- ``!``: Execute a local shell command.
- ``! [command]``: Execute a local shell command without leaving the SFTP session.

Reference: `OpenSSH server configuration <https://man.openbsd.org/sshd_config>`__.
