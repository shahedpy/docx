======
GitHub
======

GitHub supports repository collaboration, automation, and cloud development
workflows. This page collects practical GitHub CLI commands for managing
Codespaces.

GitHub Codespaces
-----------------

The GitHub CLI needs the ``codespace`` authentication scope to list and manage
your Codespaces. Refresh the stored GitHub credentials if ``gh codespace list``
returns a 403 error:

.. code-block:: bash

    gh auth refresh -h github.com -s codespace

List the Codespaces available to the authenticated GitHub account:

.. code-block:: bash

    gh codespace list

Stop a Codespace by using its full name from the list:

.. code-block:: bash

    gh codespace stop -c CODESPACE_NAME

After confirming that the Codespace is shut down, delete it:

.. warning::

    Deleting a Codespace removes that Codespace and its local changes. Verify
    the name and save any work before running the command.

.. code-block:: bash

    gh codespace delete -c CODESPACE_NAME

Verify the remaining Codespaces:

.. code-block:: bash

    gh codespace list
