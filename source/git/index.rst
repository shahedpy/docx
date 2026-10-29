===
Git
===

.. figure:: assets/git-topic-map.svg
   :alt: Git add moves selected changes from the working tree to the index. git diff --staged
         reviews that exact snapshot; git commit records it in local history. Fetch integrates
         remote knowledge and push publishes local branch history to a remote repository.
   :align: center
   :width: 100%
   :class: topic-infographic

   Review the selected snapshot before making a commit.

Overview
--------

Git is a distributed version control system. This page is a practical command
reference for recording work, collaborating through branches, inspecting
history, and recovering from mistakes.

.. toctree::
   :maxdepth: 1
   :hidden:

   github

Git and GitHub
--------------

Git tracks files and commit history in a repository. GitHub hosts remote Git
repositories and adds collaboration features such as issues, pull requests,
and Actions. Push sends local commits to GitHub; fetch or pull brings remote
history back. Git can also be used with another host or without a remote.

.. list-table:: Git and GitHub comparison
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Git
     - GitHub
   * - What it is
     - A distributed version control system.
     - A hosted platform for Git repositories and collaboration.
   * - Main role
     - Tracks file changes, branches, and commit history.
     - Stores remote repositories and provides tools such as pull requests,
       issues, and Actions.
   * - Where it works
     - On your computer; local work does not require a network connection.
     - On GitHub's hosted service, which you access over a network.
   * - Can it be used alone?
     - Yes. Git can manage a local repository without GitHub or another host.
     - GitHub hosts Git repositories; Git is used to manage their version
       history.

.. figure:: assets/git-vs-github.svg
   :alt: Git tracks working files, staged changes, and commit history locally. GitHub hosts a shared repository and adds issues, pull requests, and Actions. Push sends commits to GitHub; fetch or pull brings remote history back to Git.
   :align: center
   :width: 100%
   :class: topic-infographic

   Git is version control; GitHub is a hosting and collaboration platform.

For remote collaboration workflows, pull requests, issue linking, GitHub CLI commands, and Codespaces, see
:doc:`GitHub <github>`.

Installation
------------

.. code-block:: bash

   # macOS with Homebrew
   brew install git

   # Debian or Ubuntu
   sudo apt install git

Install Git for Windows from https://git-scm.com/downloads/win. Verify any
installation with:

.. code-block:: bash

   git --version

Configuration
-------------

Set the identity recorded in new commits:

.. code-block:: bash

   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"

Inspect the effective configuration and where each value came from:

.. code-block:: bash

   git config --list --show-origin

Create or Copy a Repository
---------------------------

.. code-block:: bash

   git init
   git clone REPOSITORY_URL

Run ``git init`` inside a new project directory, or use ``git clone`` to copy
an existing repository and its history.

Daily Change Workflow
---------------------

Inspect, stage, verify, and commit a focused change:

.. code-block:: bash

   git status --short
   git diff
   git add FILE_PATH
   git diff --cached
   git commit -m "Describe the completed change"

``git diff`` shows unstaged changes. ``git diff --cached`` shows exactly what
the next commit will contain. Use ``git add -p`` when a file contains unrelated
changes that should become separate commits.

Ignoring Files (.gitignore)
---------------------------

Prevent temporary files, build artifacts, virtual environments, and secrets
from being tracked by creating a ``.gitignore`` file in the repository root:

.. code-block:: text

   # Language virtual environments and caches
   __pycache__/
   *.py[cod]
   .venv/
   node_modules/

   # Environment variables and secrets
   .env

   # Operating system files
   .DS_Store
   Thumbs.db

Check which pattern matches a file:

.. code-block:: bash

   git check-ignore -v path/to/file

For curated templates across languages, frameworks, operating systems, and editors,
use `gitignore.io <https://www.toptal.com/developers/gitignore>`__.

Branches and Integration
------------------------

Use ``git switch`` for branches and ``git restore`` for file content. This
separates two jobs that older workflows handled with ``git checkout``.

.. code-block:: bash

   git branch
   git switch -c feature/search
   git switch main
   git merge feature/search
   git branch -d feature/search

Git normally refuses to switch when doing so would overwrite local changes; a
plain branch switch does not silently discard them.

Abort a merge with unresolved conflicts and return to the pre-merge state:

.. code-block:: bash

   git merge --abort

Rebase a private feature branch onto the current remote ``main``:

.. code-block:: bash

   git fetch origin
   git switch feature/search
   git rebase origin/main

Continue or abort after resolving conflicts:

.. code-block:: bash

   git add FILE_PATH
   git rebase --continue

   # Or abandon the entire rebase.
   git rebase --abort

Rebase rewrites commit IDs. Do not rebase a shared branch unless the team has
agreed to rewrite that history.

.. _git-trunk-based-development:

Trunk-Based Development
~~~~~~~~~~~~~~~~~~~~~~~

Integrate small changes into one shared main branch frequently. Teams can
commit directly with appropriate controls or use short-lived branches and
reviewed pull requests; trunk-based development does not require bypassing
review. Keep required checks fast, repair a broken main branch promptly, and
use :ref:`architecture-feature-flag` to hide incomplete behavior when needed.
Long-lived branches defer integration and make conflicts harder to isolate.
See :doc:`CI/CD pipelines <../devops/delivery/cicd>` for automated gates.

.. _git-monorepos:

Monorepos
~~~~~~~~~

A monorepo keeps multiple projects or services in one repository. It supports
shared tooling and coordinated changes but needs clear ownership and
dependency boundaries. Repository layout does not require every service to
release together. CI should test affected dependents when shared code changes;
directory-only filters can miss those relationships.

Temporarily Store Uncommitted Work
----------------------------------

Stash tracked changes when a short context switch is necessary:

.. code-block:: bash

   git stash push -m "WIP search form"
   git stash list
   git stash show --patch stash@{0}
   git stash apply stash@{0}

``apply`` keeps the stash until it has been verified. Remove it explicitly
after confirming the changes were restored:

.. code-block:: bash

   git stash drop stash@{0}

Add ``--include-untracked`` to ``git stash push`` only when untracked files
also need to be stored.

Inspect History and Changes
---------------------------

.. code-block:: bash

   git log --oneline --graph --decorate --all
   git show COMMIT_ID
   git diff main...feature/search
   git blame FILE_PATH
   git reflog

Use ``git log`` to understand branch history, ``git show`` to inspect one
object, and the three-dot diff to review changes introduced by a branch since
its merge base. ``git reflog`` records recent local reference movements and is
often the first recovery tool after a mistaken reset or rebase.

Undo Changes Safely
-------------------

Unstage a file while keeping its working-tree changes:

.. code-block:: bash

   git restore --staged FILE_PATH

Create a new commit that reverses a published commit:

.. code-block:: bash

   git revert COMMIT_ID

Amend the most recent local commit after staging the correction:

.. code-block:: bash

   git add FILE_PATH
   git commit --amend

Amending changes the commit ID. Avoid amending a commit that collaborators
have already based work on.

.. warning::

   ``git restore FILE_PATH`` discards unstaged changes in that file.
   ``git reset --hard`` discards tracked working-tree and staged changes.
   Inspect ``git status``, ``git diff``, and ``git diff --cached`` first, and
   save work in a commit or stash when it may be needed later.

To discard a known file's unstaged changes after verification:

.. code-block:: bash

   git diff -- FILE_PATH
   git restore FILE_PATH

Preview untracked files and directories before deleting any of them:

.. code-block:: bash

   git clean -nd

.. warning::

   ``git clean -fd`` permanently deletes the untracked paths shown by the dry
   run. Git cannot recover files it never tracked.

Remotes and Collaboration
-------------------------

.. code-block:: bash

   git remote -v
   git remote add origin REPOSITORY_URL
   git remote set-url origin HOST:USERNAME/REPOSITORY.git
   git fetch origin
   git push --set-upstream origin feature/search
   git pull --rebase origin main

``fetch`` downloads remote commits without modifying the current branch.
``pull`` fetches and then integrates; whether it merges or rebases depends on
the command and configuration.

By default, ``git fetch`` retains remote-tracking branches (such as
``origin/feature/search``) even after they have been deleted on the remote
repository. Prune stale tracking references that no longer exist on the remote:

.. code-block:: bash

   git fetch --prune origin

Use shorthand ``-p`` to prune during fetch:

.. code-block:: bash

   git fetch -p

To automatically prune stale remote-tracking references on every fetch across
all repositories:

.. code-block:: bash

   git config --global fetch.prune true

If a rebased private branch must replace its remote history, prefer:

.. code-block:: bash

   git push --force-with-lease

``--force-with-lease`` refuses the update when the remote branch moved in a way
the local repository has not observed. It is safer than ``--force``, but it
still rewrites remote history.

Tags and Releases
-----------------

Create an annotated tag and push it explicitly:

.. code-block:: bash

   git tag -a v1.2.0 -m "Release v1.2.0"
   git show v1.2.0
   git push origin v1.2.0

Debug with Bisect
-----------------

``git bisect`` uses binary search to find the commit that introduced a bug:

.. code-block:: bash

   git bisect start
   git bisect bad
   git bisect good KNOWN_GOOD_COMMIT

Test the checked-out revision and mark it with ``git bisect good`` or
``git bisect bad``. Finish with:

.. code-block:: bash

   git bisect reset

Work on Multiple Branches
-------------------------

A worktree adds another working directory backed by the same repository:

.. code-block:: bash

   git worktree add ../project-hotfix -b hotfix/login main
   git worktree list

Remove a worktree through Git after its work has been committed or otherwise
saved:

.. code-block:: bash

   git worktree remove ../project-hotfix

Core Concepts
-------------

- **Working tree** - The files currently checked out for editing.
- **Staging area** - The proposed contents of the next commit.
- **Commit** - An immutable snapshot with parent history and metadata.
- **Branch** - A movable name pointing to a commit.
- **HEAD** - The currently checked-out branch or commit.
- **Remote-tracking branch** - A local record such as ``origin/main`` of the
  last fetched remote state.
- **Merge** - Combines histories, sometimes with a merge commit.
- **Rebase** - Replays commits on a new base and creates new commit IDs.
- **Reflog** - A local record of recent reference positions used for recovery.

References
----------

- `Official Git documentation <https://git-scm.com/docs>`__
- `git fetch <https://git-scm.com/docs/git-fetch>`__
- `git switch <https://git-scm.com/docs/git-switch>`__
- `git restore <https://git-scm.com/docs/git-restore>`__
- `git revert <https://git-scm.com/docs/git-revert>`__
- `Pro Git book <https://git-scm.com/book/en/v2>`__
- `Trunk-based development <https://trunkbaseddevelopment.com/>`__
- `Learn Git Branching <https://learngitbranching.js.org/>`__
