======
GitHub
======

GitHub hosts Git repositories and supports development collaboration through
SSH authentication, pull requests, issue linking, and the GitHub CLI (``gh``).
This page covers SSH key verification, collaboration workflows on GitHub,
and command-line management for authentication, repository inspection, pull
requests, and Codespaces.

.. _github-ssh-authentication:

SSH Key Authentication
----------------------

GitHub supports public-key cryptography via OpenSSH for authenticating Git
operations such as ``git clone``, ``git push``, and ``git fetch`` without
transmitting passwords or personal access tokens in plain text.

Test the SSH Connection
~~~~~~~~~~~~~~~~~~~~~~~

Verify that your local SSH key is properly registered and accepted by GitHub:

.. code-block:: bash

   ssh -T git@github.com

Command breakdown:

- ``ssh``: Invokes the OpenSSH client.
- ``-T``: Disables pseudo-terminal (PTY) allocation. GitHub does not grant
  interactive shell access; passing ``-T`` ensures SSH tests authentication
  cleanly without attempting to allocate an interactive terminal session.
- ``git@github.com``: Connects to the host ``github.com`` using the username
  ``git``. GitHub identifies your personal account or repository from the
  cryptographic public key presented during the handshake, not from the SSH
  login username.

Expected output upon successful authentication:

.. code-block:: text

   Hi USERNAME! You've successfully authenticated, but GitHub does not provide shell access.

.. note::

   GitHub greets you with your actual GitHub username, confirming that your public
   key is correctly mapped to your account. The OpenSSH client exits with return
   code ``1`` after printing this message because GitHub closes the connection
   without starting an interactive shell. This is normal and indicates that
   authentication succeeded.

If you are using a repository-specific or organization deploy key rather than an
individual account key, GitHub outputs the repository path instead:

.. code-block:: text

   Hi OWNER/REPOSITORY! You've successfully authenticated, but GitHub does not provide shell access.

Specify a Custom Identity Key
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When your system stores multiple SSH keys (such as work and personal keys), specify
the private key directly with the ``-i`` flag:

.. code-block:: bash

   ssh -T -i ~/.ssh/id_ed25519 git@github.com

Verbose Debugging
~~~~~~~~~~~~~~~~~

If authentication fails with ``git@github.com: Permission denied (publickey)``,
run the test command with verbose logging to inspect the offered keys and
handshake trace:

.. code-block:: bash

   ssh -Tv git@github.com

Common root causes revealed in the debug output:

* **Unloaded private key**: The SSH agent is not running or the key has not been
  added. Check loaded identities with ``ssh-add -l``, or add your key with
  ``ssh-add ~/.ssh/id_ed25519``.
* **Unregistered public key**: The public key content (from ``~/.ssh/id_ed25519.pub``)
  has not been added to your GitHub account under **Settings → SSH and GPG keys**.
* **Overly permissive file permissions**: OpenSSH rejects keys with loose
  permissions. Ensure strict POSIX permissions:

  .. code-block:: bash

     chmod 700 ~/.ssh
     chmod 600 ~/.ssh/id_*
     chmod 644 ~/.ssh/*.pub
     chmod 600 ~/.ssh/config

SSH over HTTPS Port 443
~~~~~~~~~~~~~~~~~~~~~~~

When working behind strict corporate firewalls, proxies, or restricted Wi-Fi
networks that block outgoing traffic on TCP port ``22``, test the SSH
connection over the HTTPS port (``443``) using GitHub's alternative hostname:

.. code-block:: bash

   ssh -T -p 443 git@ssh.github.com

To route all future GitHub SSH operations through port 443 automatically, add
this configuration to ``~/.ssh/config``:

.. code-block:: text

   Host github.com
       HostName ssh.github.com
       User git
       Port 443
       IdentityFile ~/.ssh/id_ed25519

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
4. Inspect the pull request tabs—**Conversation** for feedback, **Commits** for
   the branch's commit sequence, **Checks** for automated CI results, and
   **Files changed** for line-by-line diffs. Address review comments by pushing
   further commits to the pull request branch.
5. Merge the pull request after the required reviews and checks pass.

.. figure:: assets/github-pull-request-merge-strategies.svg
   :alt: Pull request review gate showing Conversation, Commits, Checks, and Files changed tabs leading to three GitHub merge strategies: Create a merge commit (preserves branch commits plus merge commit M), Squash and merge (combines PR commits into one commit S), and Rebase and merge (replays branch commits linearly onto main).
   :align: center
   :width: 100%
   :class: topic-infographic

   Review pull request tabs before selecting a merge strategy on GitHub.

Merge Strategies
~~~~~~~~~~~~~~~~

GitHub offers three ways to integrate a pull request into the base branch
(``main``):

- **Create a merge commit**: Preserves every commit from the pull request branch
  and adds a two-parent merge commit on the base branch.
- **Squash and merge**: Combines all commits from the pull request branch into
  one commit on the base branch, keeping main history concise when a branch has
  many small work-in-progress commits.
- **Rebase and merge**: Replays each commit from the pull request branch
  linearly onto the base branch with new commit IDs and no merge commit.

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

Open-Source Discovery and Contribution
--------------------------------------

Use the directory and forge that match the project, then follow its
contribution guide and verify its license before changing or reusing code.

.. figure:: assets/open-source-contribution-path.svg
   :alt: Four milestones move from discovering a project to checking its
         license and activity, choosing a suitable issue, and preparing a
         contribution. Package metadata and profile tools support discovery
         and project presentation.
   :align: center
   :width: 100%
   :class: topic-infographic

   Check project fit and contribution guidance before opening a change.

.. list-table:: Open-Source Project Resources by Task
   :header-rows: 1
   :widths: 22 78

   * - Task
     - Resources
   * - Host or browse repositories
     - `GitHub <https://github.com/>`__, `GitLab <https://gitlab.com/>`__,
       and `Codeberg <https://codeberg.org/>`__ provide Git hosting and
       collaboration. Codeberg focuses on free and open-source projects.
   * - Discover projects and packages
     - `Open Source Alternatives <https://opensourcealternative.to/>`__
       helps find open-source replacements; `Awesome Lists
       <https://awesome.re/>`__ collect curated resources; `Libraries.io
       <https://libraries.io/>`__ indexes open-source packages and dependency
       metadata.
   * - Find a first task
     - `Up For Grabs <https://up-for-grabs.net/>`__ lists projects with
       tasks intended for new contributors. `First Contributions
       <https://firstcontributions.github.io/>`__ walks through a first
       contribution workflow.
   * - Present project activity
     - `GitHub Readme Stats
       <https://github.com/anuraghazra/github-readme-stats>`__ creates
       profile cards from GitHub activity. `Shields.io
       <https://shields.io/>`__ generates status badges for READMEs and
       project pages.

Review an upstream project's license, maintenance history, contribution
instructions, and task scope before choosing an issue. A badge or activity
stat is only a summary; inspect the repository itself.

Related Topics
--------------

- :doc:`Git Command Reference <index>`
- :doc:`Secure Shell (SSH) and Network Device Management <../networking/ssh>`

References
----------

- `Testing your SSH connection to GitHub <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection>`__
- `Using SSH over the HTTPS port <https://docs.github.com/en/authentication/troubleshooting-ssh/using-ssh-over-the-https-port>`__
- `GitHub CLI Manual <https://cli.github.com/manual/>`__
- `About Pull Requests <https://docs.github.com/en/pull-requests/get-started/about-pull-requests>`__
