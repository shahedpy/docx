===========
SFTP Backup
===========

Step 1 — Create backup users
============================

For each client:

.. code-block:: bash

    sudo useradd -m -s /usr/sbin/nologin client1
    sudo passwd -l client1

Repeat for each client.

Step 2 — Create standardized directory layout
=============================================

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

    sudo chown root:root /backup/client2
    sudo chown client2:client2 /backup/client2/data

Step 3 — Add SSH keys
====================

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
=======================

Edit SSH config:

.. code-block:: bash

    sudo nano /etc/ssh/sshd_config

Add at the end:

.. code-block:: bash

    Match User client1
        ChrootDirectory /backup/client1
        ForceCommand internal-sftp
        AllowTcpForwarding no
        X11Forwarding no
        PermitTTY no
        PasswordAuthentication no

    Match User client2
        ChrootDirectory /backup/client2
        ForceCommand internal-sftp
        AllowTcpForwarding no
        X11Forwarding no
        PermitTTY no
        PasswordAuthentication no

Restart SSH:

.. code-block:: bash

    sudo systemctl restart sshd


.. code-block:: bash

    Host NAME
        HostName IP
        User username
        IdentityFile ~/.ssh/id_ed25519_[project_name]
        IdentitiesOnly yes
        PasswordAuthentication no
        StrictHostKeyChecking no