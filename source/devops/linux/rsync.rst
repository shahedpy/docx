Rsync
=====

.. figure:: assets/rsync-topic-map.svg
   :alt: Source and destination file blocks are compared. For a delta transfer, unchanged
         destination blocks can be reused while changed data crosses SSH and reconstructs the
         destination file. Local or whole-file modes can send full files instead. A dry-run previews
         planned changes.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare source and destination, then transfer the required data.

Rsync is a file synchronization tool commonly used for copying files between
local and remote systems.

Common Commands
---------------

.. code-block:: bash

   rsync -av source/ destination/
   rsync -avz source/ user@example.com:/path/to/destination/
