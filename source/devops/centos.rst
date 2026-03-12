CentOS
======

Passwordless Sudo Configuration
-------------------------------

1. Open the sudoers file safely:

.. code-block:: bash

    sudo EDITOR=nano visudo

2. Add the passwordless line.

Scroll to the bottom and add:

.. code-block:: text

    [username] ALL=(ALL) NOPASSWD: ALL

