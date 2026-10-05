======
GitHub
======

GitHub supports repository collaboration, automation, and cloud development
workflows. This page explains pull request collaboration and issue linking, and
collects practical GitHub CLI commands for managing Codespaces.

.. _github-pull-requests:

Pull Requests
-------------

A pull request (PR) proposes merging changes from one branch into another. It
gives collaborators a place to review the changes, discuss them, and check
automated test results before merging.

Typical workflow:

1. Create a branch and commit a focused change. See :doc:`Git <../git/index>`
   for branch, commit, and push commands.
2. Push the branch to GitHub, then select **Pull requests** and **New pull
   request**. Choose the base branch that should receive the change and the
   branch containing your commits.
3. Describe the change, why it is needed, and how you checked it. Link the
   related issue with a closing keyword as described below.
4. Review the **Files changed** tab and the required checks. Address review
   feedback by pushing further commits to the pull request branch.
5. Merge the pull request after the required reviews and checks pass.

Close an Issue from a Pull Request
----------------------------------

Add a closing keyword followed by the issue reference to the pull request
description. For an issue in the same repository, use its number:

.. code-block:: text

   Closes #42

For an issue in another repository, include its owner and repository:

.. code-block:: text

   Fixes acme/service#42

GitHub recognizes these closing keywords: ``close``, ``closes``, ``closed``,
``fix``, ``fixes``, ``fixed``, ``resolve``, ``resolves``, and ``resolved``.
You can include more than one issue reference in the description:

.. code-block:: text

   Closes #42, fixes #57

The keyword links the issue to the pull request. GitHub closes the issue when
the pull request is merged into the default branch of the repository it
targets; opening the pull request alone does not close it. GitHub only
interprets these keywords when the pull request targets the default branch. If
the pull request targets another branch, the keywords do not create the link
or close the issue.

See GitHub's `pull request guide`_ and `issue-linking instructions`_ for more
details.

.. _pull request guide: https://docs.github.com/en/pull-requests/get-started/about-pull-requests
.. _issue-linking instructions: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue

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
