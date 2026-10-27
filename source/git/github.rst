======
GitHub
======

GitHub hosts Git repositories and supports development collaboration through
pull requests, issue linking, and the GitHub CLI (``gh``). This page covers
collaboration workflows on GitHub alongside command-line management for
authentication, repository inspection, pull requests, and Codespaces.

.. _github-pull-requests:

Pull Requests
-------------

A pull request (PR) proposes merging changes from one branch into another. It
gives collaborators a place to review the changes, discuss them, and check
automated test results before merging.

Typical workflow:

1. Create a branch and commit a focused change. See :doc:`Git <index>`
   for branch, commit, and push commands.
2. Push the branch to GitHub, then select **Pull requests** and **New pull
   request**. Choose the base branch that should receive the change and the
   branch containing your commits. Alternatively, create the pull request
   directly from your terminal with ``gh pr create`` (see :ref:`github-cli-pr`).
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
6. After the change is merged or declined, update your local clone, prune
   deleted remote tracking references with ``git fetch --prune``, and remove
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
See :doc:`Git <index>` for staging, branch, remote, and review commands.

.. _github-cli:

GitHub CLI (gh)
---------------

The official GitHub CLI (``gh``) brings GitHub workflows—including authentication,
repository inspection, pull request management, and Codespaces—directly to your
terminal.

Authentication
~~~~~~~~~~~~~~

Inspect your current authentication status and active token scopes, or log in to
your GitHub account:

.. code-block:: bash

   gh auth status

   gh auth login

Running ``gh auth login`` launches an interactive prompt to choose your preferred
protocol (HTTPS or SSH), authentication method (browser or personal access token),
and target host.

Inspect Repositories
~~~~~~~~~~~~~~~~~~~~

Inspect the repository for the current directory:

.. code-block:: bash

   gh repo view

Pass ``--web`` (``gh repo view --web``) to open the repository in your default
web browser.

.. _github-cli-pr:

Manage Pull Requests
~~~~~~~~~~~~~~~~~~~~

List existing pull requests or create a new pull request directly from your
working branch:

.. code-block:: bash

   gh pr list

   gh pr create \
     --base main \
     --head [b] \
     --title "[Title]" \
     --body "[Description]"

Command options:

- ``--base main``: The target branch that will receive your changes.
- ``--head [b]``: The branch containing your commits. Replace ``[b]`` with your branch name. If omitted, ``gh`` uses the currently checked-out branch.
- ``--title "[Title]"``: The title for the pull request.
- ``--body "[Description]"``: The pull request description. Include closing keywords such as ``Closes #42`` to automatically close linked issues upon merge (see :ref:`github-pull-requests`).

.. tip::

   Running ``gh pr create`` without arguments starts an interactive command-line
   wizard. To open GitHub's web interface with your title and description prefilled,
   add the ``--web`` flag (``gh pr create --web``).

.. _github-codespaces:

GitHub Codespaces
~~~~~~~~~~~~~~~~~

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
