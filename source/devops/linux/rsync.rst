.. _rsync:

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

Overview
--------

Rsync (Remote Sync) is a fast and versatile command-line utility for copying
and synchronizing files and directories locally or across a remote network.
Unlike simple copy utilities like ``cp`` or ``scp``, ``rsync`` uses a delta-transfer
algorithm that identifies differences between source and destination, sending only
the modified portions of files to minimize network overhead and disk I/O.

In addition to transferring files, ``rsync`` is widely used to **compare directories**,
detect configuration drift, inspect attribute changes, and perform safe dry-run
verifications before committing changes.

Common Attributes and Options
-----------------------------

The following options and attributes control recursive comparison, file metadata
handling, diagnostic output, and dry-run execution:

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Flag / Option
     - Description
   * - ``-a``, ``--archive``
     - Compare recursively, including file attributes.
   * - ``-v``, ``--verbose``
     - Verbose output.
   * - ``-n``, ``--dry-run``
     - Dry run; nothing is modified.
   * - ``-c``, ``--checksum``
     - Compare file contents using checksums.
   * - ``--itemize-changes``
     - Show missing or different files and directories.

Detailed Flag Behavior
~~~~~~~~~~~~~~~~~~~~~~

* **``-a`` (``--archive``)**: Compare recursively, including file attributes.
  Archive mode enables recursive directory traversal while preserving symbolic
  links, file permissions (modes), modification timestamps, group ownership,
  user ownership, and special/device files (equivalent to ``-rlptgoD``).
* **``-v`` (``--verbose``)**: Verbose output. Increases verbosity during
  execution, displaying names of transferred files and a summary of bytes
  read and written. Multiple ``-v`` flags (such as ``-vv``) provide deeper debugging
  details.
* **``-n`` (``--dry-run``)**: Dry run; nothing is modified. Performs a trial
  execution that outputs everything that would happen without writing, copying,
  or deleting any files on disk. Always run with ``-n`` first when testing complex
  or destructive sync commands.
* **``-c`` (``--checksum``)**: Compare file contents using checksums. By default,
  ``rsync`` uses a quick check comparing only file size and last-modified timestamp.
  Passing ``-c`` forces a cryptographic checksum (MD5 or MD4 depending on version)
  on all files whose sizes match, detecting silently altered content even when
  timestamps match.
* **``--itemize-changes`` (or ``-i``)**: Show missing or different files and
  directories. Outputs a concise 11-character status prefix for each entry that
  differs between source and destination, clarifying why an item would be updated
  (e.g., size, timestamp, permissions, or missing status).

Additional Useful Flags
~~~~~~~~~~~~~~~~~~~~~~~

* **``-z`` (``--compress``)**: Compresses file blocks during transfer to speed up
  network transmissions.
* **``-P``**: Equivalent to ``--partial --progress``; preserves partially transferred
  files and shows real-time transfer speed and percentage.
* **``--delete``**: Removes files from the destination directory that no longer exist
  in the source directory, keeping them strictly mirrored.
* **``-e "ssh"``**: Specifies the remote shell transport, enabling custom ports
  (such as ``-e "ssh -p 2222"``) or specific SSH key identities.

Comparing Directories Without Modifying Files
---------------------------------------------

A primary use case for combining these attributes is inspecting differences between
two directories or verifying replica integrity before running an actual synchronization:

.. code-block:: bash

   # Dry run comparison using checksums and itemized change reporting
   rsync -avnc --itemize-changes /path/to/source/ /path/to/destination/

Command breakdown:

* ``-a`` recurses into subdirectories and evaluates file attributes.
* ``-v`` produces diagnostic terminal output.
* ``-n`` prevents any changes from being written to disk.
* ``-c`` ensures files with identical timestamps but modified content are flagged.
* ``--itemize-changes`` reveals exactly which files are new, altered, or missing.

Interpreting Itemized Change Output
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each line printed by ``--itemize-changes`` begins with an 11-character code explaining
the item status:

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Output Pattern
     - Meaning
   * - ``>f+++++++++``
     - New file missing on destination; will be created.
   * - ``cd+++++++++``
     - New directory missing on destination; will be created.
   * - ``>f.st......``
     - File exists on both sides, but **size** (``s``) and **timestamp** (``t``) differ.
   * - ``>f..c......``
     - File size matches, but **checksum** (``c``) differs.
   * - ``>f.p......``
     - File contents match, but **permissions** (``p``) differ.
   * - ``>f.o......``
     - File **owner** (``o``) or **group** (``g``) differs.
   * - ``*deleting``
     - File exists on destination but not source (when using ``--delete``).

The Trailing Slash Rule
-----------------------

In ``rsync``, a trailing slash on the source directory path fundamentally changes
the transfer behavior:

* **With trailing slash** (``source/``): Transfers the **contents** of ``source/``
  directly into the destination directory without creating an enclosing folder.
* **Without trailing slash** (``source``): Copies the **directory itself** into
  the destination, resulting in ``destination/source/...``.

.. code-block:: bash

   # Copies files inside source into destination: destination/file1.txt
   rsync -av /srv/data/ /srv/backup/

   # Copies the directory itself into destination: destination/data/file1.txt
   rsync -av /srv/data /srv/backup/

Common Commands
---------------

Local Synchronization
~~~~~~~~~~~~~~~~~~~~~

Sync contents between two local paths, preserving permissions and timestamps:

.. code-block:: bash

   rsync -av /path/to/source/ /path/to/destination/

Remote Synchronization Over SSH
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sync local files to a remote server over an encrypted SSH connection:

.. code-block:: bash

   rsync -avz /path/to/source/ user@example.com:/path/to/destination/

Sync with non-standard SSH port and progress monitoring:

.. code-block:: bash

   rsync -avzP -e "ssh -p 2222" /path/to/source/ user@example.com:/path/to/destination/

Exact Directory Mirroring
~~~~~~~~~~~~~~~~~~~~~~~~~

Mirror a directory exactly, deleting files in the destination that were removed
from the source:

.. warning::

   Always perform a dry run (``-n``) before using ``--delete`` to avoid accidental
   data destruction.

.. code-block:: bash

   # Preview which files would be transferred and deleted
   rsync -avn --delete /path/to/source/ /path/to/destination/

   # Execute the synchronization once confirmed
   rsync -av --delete /path/to/source/ /path/to/destination/

Verification
------------

Confirm successful synchronization and verify directory parity:

1. **Check Exit Codes**: ``rsync`` returns ``0`` on complete success.
2. **Re-run in Dry-Run Mode**: Running the comparison command again should show
   zero modified or missing files:

   .. code-block:: bash

      rsync -avnc --itemize-changes /path/to/source/ /path/to/destination/

Related Topics
--------------

* :doc:`Linux Command Reference <commands>`
* :doc:`Linux System Administration <system_administration>`
* :doc:`Linux Administration and DevOps Fundamentals <administration_fundamentals>`
* :doc:`Backup and Recovery Strategies <../backup_recovery>`
