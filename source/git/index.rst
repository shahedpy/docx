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

For remote collaboration workflows, SSH authentication, pull requests, issue linking, GitHub CLI commands, and Codespaces, see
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

When ``git commit`` succeeds, Git prints the active branch, a short commit ID
(for example, ``dea9368``), the commit message, and a file-change summary. That
abbreviated SHA hash permanently identifies the saved snapshot so you can inspect
diff output or return to it later.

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

A branch creates a separate line of work so you can build or test an idea
without disturbing ``main``. Use ``git switch`` for branches and ``git restore``
for file content; this separates two jobs that older workflows handled with
``git checkout``.

.. code-block:: bash

   git branch
   git switch -c feature/search
   git switch main
   git merge feature/search
   git branch -d feature/search

``git branch`` marks the currently checked-out branch (``HEAD``) with ``*``.
Git normally refuses to switch when doing so would overwrite local changes; a
plain branch switch does not silently discard them.

Once a branch is ready, ``git merge`` joins its history back into the target
branch (creating a merge commit with two parent commits when both branches have
diverged).

.. figure:: assets/git-branch-and-merge.svg
   :alt: Commit graph showing main advancing through three commits before branching to add-quiz for two isolated commits, then rejoining main at merge commit 233b99b via git merge, paired with git branch and git log --oneline --graph --all terminal output.
   :align: center
   :width: 100%
   :class: topic-infographic

   Branching isolates experimental commits while ``git merge`` rejoins both lines of work.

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

Apply one commit from another branch without merging that branch's full
history:

.. code-block:: bash

   git switch main
   git cherry-pick COMMIT_ID

Git applies the selected commit's change and creates a new commit on the
current branch. If conflicts occur, resolve them and continue, or abort the
operation:

.. code-block:: bash

   git status
   git add FILE_PATH
   git cherry-pick --continue

   # Or abandon the cherry-pick.
   git cherry-pick --abort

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

To stash selected hunks interactively, use patch mode. Git prompts for each
change; choose whether to stash it, skip it, split it into smaller hunks, or
edit the patch:

.. code-block:: bash

   git stash -p

Inspect History and Changes
---------------------------

.. figure:: assets/git-commit-history-diff.svg
   :alt: Left panel shows git log --oneline listing commit snapshots newest first with 7-character snapshot IDs (3e5d0bb, e4bafb9, dea9368). Right panel shows unified git diff output with hunk header @@ -1,3 +1,4 @@, removed line prefixed with minus, and added line prefixed with plus.
   :align: center
   :width: 100%
   :class: topic-infographic

   ``git log --oneline`` lists commit snapshots newest first; ``git diff`` and ``git show`` display line-by-line changes.

.. code-block:: bash

   git log --oneline --graph --decorate --all
   git log --patch -n 1
   git show COMMIT_ID
   git diff main...feature/search
   git blame FILE_PATH
   git rev-parse HEAD
   git reflog

``git log --oneline`` lists commits newest first, pairing each short snapshot
ID with its subject line; adding ``--graph --all`` renders branch and merge
forks directly in the terminal. In unified diff output (``git diff``,
``git log --patch``, or ``git show``), hunk headers such as ``@@ -1,3 +1,4 @@``
show line ranges, ``-`` marks removed lines, and ``+`` marks added lines.
Use ``git log --patch -n 1`` to review the latest commit and its code changes.
``git blame FILE_PATH`` annotates each line with the commit that last changed
it; follow that commit in the log to understand the surrounding history.
``git rev-parse HEAD`` prints the full object ID for the current commit, which
is useful in scripts. The ID length depends on the repository's object format.
Use ``git show`` to inspect one object and the three-dot diff to review changes
introduced by a branch since its merge base. ``git reflog`` records recent
local reference movements and is often the first recovery tool after a
mistaken reset or rebase.

Undo Changes Safely
-------------------

Unstage a file while keeping its working-tree changes:

.. code-block:: bash

   git restore --staged FILE_PATH

Create a new commit that reverses a published commit while keeping the
existing commit history intact:

.. code-block:: bash

   git revert COMMIT_ID
   git revert --no-edit HEAD

``git revert`` adds a new commit (for example, ``Revert "Change greeting"``)
whose changes cancel the target commit. Because it moves branch history forward
instead of rewriting commit IDs, ``git revert`` is safe for commits already
pushed to a shared branch. Pass ``--no-edit`` to accept Git's default revert
message without opening an editor.

.. figure:: assets/git-revert-vs-reset.svg
   :alt: Dual-track comparison showing git revert appending a new inverse commit ff1d91f ahead of bad commit 4ab271e while keeping shared history intact, contrasted with git reset rewinding the branch pointer backward and detaching 4ab271e for local-only use.
   :align: center
   :width: 100%
   :class: topic-infographic

   ``git revert`` preserves shared history by adding an inverse commit; ``git reset`` rewinds the branch pointer locally.

Amend the most recent local commit after staging the correction:

.. code-block:: bash

   git add FILE_PATH
   git commit --amend

Amending changes the commit ID. Avoid amending a commit that collaborators
have already based work on.

Move the current branch back one commit while keeping that commit's changes
staged so they can be edited or recommitted:

.. code-block:: bash

   git reset --soft HEAD~1

Use this only when rewriting the local branch history is appropriate. Avoid
resetting a commit that others have based work on.

To make the current local branch point to the latest fetched ``origin/main``
and update tracked files to match it:

.. code-block:: bash

   git fetch origin
   git reset --hard origin/main

.. warning::

   ``git reset --hard origin/main`` moves the current branch and replaces its
   index and tracked working-tree files with that commit's contents. It can
   discard staged and unstaged tracked changes, and local commits may no
   longer be reachable from the branch. Check ``git status --short --branch``
   and save any work you need before running it. Untracked files are generally
   left alone unless they obstruct writing tracked paths.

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

.. tip::

   When working with SSH remotes (such as ``git@github.com:owner/repo.git``),
   verify your public key authentication before pushing or fetching: see
   :ref:`github-ssh-authentication`.

``git push`` uploads your local branch commits to the remote repository so
collaborators can view or pull them. ``git fetch`` downloads remote commits and
updates remote-tracking branches (such as ``origin/main``) without modifying
your current branch. ``git pull`` runs ``fetch`` and then integrates those
changes into your checked-out branch; when local ``main`` has no diverged
commits, ``git pull`` performs a **fast-forward** update (advancing the branch
pointer cleanly without creating a merge commit). Whether ``git pull`` merges or
rebases when branches have diverged depends on the flags and repository
configuration.

.. figure:: assets/git-push-pull-sync.svg
   :alt: Bidirectional sync diagram between Local Repository and Remote on GitHub showing git push uploading commits, git fetch updating origin/main without changing local branches, and git pull fast-forwarding local main from 233b99b to teammate commit e291a17.
   :align: center
   :width: 100%
   :class: topic-infographic

   ``git push`` publishes local commits; ``git fetch`` updates tracking refs; ``git pull`` integrates remote commits locally.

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

Delete Local Branches with Gone Upstreams
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pruning remote-tracking references does not delete local branches. To clean up
local branches after their upstream branches have been removed, switch to your
integration branch (such as ``main``) and update it first.

Fetch and review the candidates before deleting anything. In the output of
``git branch -vv``, look for upstreams marked ``gone``:

.. code-block:: bash

   git fetch origin --prune
   git branch -vv

.. warning::

   The loop below deletes local branches whose configured upstream is missing.
   Its filter covers all local branches, including those tracking other remotes;
   only ``origin`` is fetched and pruned. Review every candidate first.

.. code-block:: bash

   git fetch origin --prune
   git for-each-ref --format='%(refname:short) %(upstream:track)' refs/heads |
     awk '$2 == "[gone]" {print $1}' |
     while IFS= read -r branch; do
       git branch -d -- "$branch"
     done

``upstream:track`` reports ``[gone]`` for a missing upstream reference. Branches
without an upstream are skipped. ``-d`` retains Git's merge safety check and
refuses to delete branches checked out in any worktree. With the upstream gone,
the merge check uses ``HEAD``. Squash-merged or rebased work may fail this check;
review it before considering any forced deletion.

Verify which local branches remain:

.. code-block:: bash

   git branch -vv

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

Git checks out a commit between the known good and bad revisions. Test that
revision, then mark it with ``git bisect good`` or ``git bisect bad``. Repeat
until Git identifies the first bad commit. The result is most useful when the
bug changes from absent to present in a single line of project history. Finish
the session and return to the branch state from before bisecting with:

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
- `git for-each-ref <https://git-scm.com/docs/git-for-each-ref>`__
- `git branch <https://git-scm.com/docs/git-branch>`__
- `git switch <https://git-scm.com/docs/git-switch>`__
- `git restore <https://git-scm.com/docs/git-restore>`__
- `git revert <https://git-scm.com/docs/git-revert>`__
- `Pro Git book <https://git-scm.com/book/en/v2>`__
- `Trunk-based development <https://trunkbaseddevelopment.com/>`__
- `Learn Git Branching <https://learngitbranching.js.org/>`__
