Ubuntu Server Preparation
=========================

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

.. code-block:: bash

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

Install Nginx
-------------

Install nginx and enable it to start on boot:

.. code-block:: bash

    sudo apt install nginx -y
    sudo systemctl enable --now nginx

Install Firewalld
-----------------

Install firewalld and enable it to start on boot:

.. code-block:: bash

    sudo apt install firewalld -y
    sudo systemctl enable --now firewalld
