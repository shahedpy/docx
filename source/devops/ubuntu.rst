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
