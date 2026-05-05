Ubuntu Server Preparation
=========================

Switch to the root user to perform administrative tasks:

.. code-block:: bash

    su -

Create a New User
-----------------

.. code-block:: bash

    sudo adduser username

.. Replace ``username`` with the desired username for the new user account.

Switch to the newly created user account:

.. code-block:: bash

    su - username

Update Package Lists
--------------------

.. code-block:: bash

    sudo apt update -y && sudo apt upgrade -y
