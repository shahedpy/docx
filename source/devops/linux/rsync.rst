Rsync
=====

Visual Summary
--------------

.. figure:: assets/rsync-topic-map.svg
   :alt: Rsync Transfers Only Differences showing Source tree, Compare, Transfer, Destination, Verify
   :align: center
   :width: 100%
   :class: topic-infographic

   A trailing slash changes whether rsync copies the source directory or only its contents.

Rsync is a file synchronization tool commonly used for copying files between
local and remote systems.

Common Commands
---------------

.. code-block:: bash

   rsync -av source/ destination/
   rsync -avz source/ user@example.com:/path/to/destination/
