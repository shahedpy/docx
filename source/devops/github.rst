======
GitHub
======

GitHub hosts Git repositories and supports development collaboration through
pull requests and issue linking. This page also includes GitHub CLI commands
for managing Codespaces.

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

Contribute to an Open-source Project
-------------------------------------

An open-source contribution begins with the project's current contribution
guide, code of conduct, license, and issue discussion. Check whether the
maintainers want a bug report, design proposal, or pull request before doing
work that may not fit the project's direction.

For a project that uses a fork workflow:

1. Fork the repository and clone your fork. Keep the original project as the
   ``upstream`` remote and your fork as ``origin``.
2. Read the contribution and test instructions. Create a focused branch from
   the current default branch.
3. Make a small change, run the documented checks, and write a clear commit
   message. Do not include unrelated formatting or generated files.
4. Push the branch to your fork and open a pull request against the intended
   upstream branch. Explain the reason, summarize the change, and report what
   you checked.
5. Respond to review feedback with follow-up commits. Keep the branch current
   using the repository's preferred merge or rebase policy.
6. After the change is merged or declined, update your local clone and remove
   the completed branch when it is no longer needed.

Example remote setup after cloning your fork:

.. code-block:: bash

   git remote add upstream UPSTREAM_REPOSITORY_URL
   git remote -v
   git fetch upstream
   git switch -c fix/clear-description upstream/main

Use the actual default branch name and project workflow. For first-time
contributors, documentation corrections, small reproducible bug fixes, and
well-scoped tests are often easier to review than a broad redesign.

Before opening a pull request, confirm that no credentials, personal data,
generated build output, or files outside the requested scope are included.
See :doc:`Git <../git/index>` for staging, branch, remote, and review commands.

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
