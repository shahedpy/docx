Rsync
=====

Visual Summary
--------------

.. figure:: assets/rsync-topic-map.svg
   :alt: Topic map of the key areas covered by Rsync
   :align: center
   :width: 100%

   Key concepts and workflows covered in Rsync.

Rsync is a file synchronization tool commonly used for copying files between
local and remote systems.

Common Commands
---------------

.. code-block:: bash

   rsync -av source/ destination/
   rsync -avz source/ user@example.com:/path/to/destination/
