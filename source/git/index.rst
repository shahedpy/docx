===
Git
===

Visual Summary
--------------

.. figure:: assets/git-topic-map.svg
   :alt: Git Change Lifecycle showing Working tree, Staging area, Commit, Branch and rebase, Remote
   :align: center
   :width: 100%
   :class: topic-infographic

   git status and git diff reveal what will change before a commit or integration step.

Overview
--------

Git is a distributed version control system widely used for source code
management. This document provides a concise reference for common Git
commands, branching workflows, and best practices.

Installation
------------

- macOS: `brew install git`
- Debian/Ubuntu: `sudo apt install git`
- CentOS/RHEL: `sudo yum install git`
- Windows: Install via Git for Windows (https://git-scm.com/downloads)

Configuring Git
---------------

Set your name and email once per machine:

.. code-block:: bash

    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"

Essential Git Commands
----------------------

**01. git init**

Creates a new local repository in the current directory.

.. code-block:: bash

    git init

**02. git clone**

Copies an existing remote repository to your local machine.

.. code-block:: bash

    git clone REPOSITORY_URL

**03. git status**

Shows the state of your working directory and staging area, displaying
modified files and changes ready to be committed.

.. code-block:: bash

    git status

**04. git add**

Adds changes in your working directory to the staging area, preparing
them for the next commit.

.. code-block:: bash

    git add FILE_PATH
    git add -A  # stage all changes

**05. git commit**

Records the changes in the staging area as a new snapshot in the local
repository, along with a message describing the changes.

.. code-block:: bash

    git commit -m "message"

**06. git push**

Uploads the local changes to the remote repository, usually on a platform
like GitHub or GitLab.

.. code-block:: bash

    git push origin BRANCH_NAME

**07. git pull**

Downloads the latest commits from a remote repository and merges them
with your local branch.

.. code-block:: bash

    git pull origin BRANCH_NAME

**08. git branch**

Lists, creates, renames, or deletes branches in your local repository.
A branch is a pointer to a specific commit.

.. code-block:: bash

    git branch              # list branches
    git branch BRANCH_NAME     # create branch
    git branch -d BRANCH_NAME  # delete branch

**09. git checkout**

Switches your working directory to a different branch or commit,
discarding any uncommitted changes.

.. code-block:: bash

    git checkout BRANCH_NAME
    git checkout -b BRANCH_NAME  # create and switch

**10. git merge**

Combines the changes from one branch into another branch, creating a new
commit if there are no conflicts.

.. code-block:: bash

    git merge BRANCH_NAME

**11. git diff**

Shows the differences between two commits, branches, files, or the
working directory and staging area.

.. code-block:: bash

    git diff

**12. git log**

Shows the history of commits in the current branch, along with their
messages, authors, and dates.

.. code-block:: bash

    git log

Branching Workflow
------------------

- Create and switch: `git checkout -b feature/my-feature`
- Switch: `git checkout main`
- Merge branch into current: `git merge feature/my-feature`
- Rebase: `git rebase main` (use with care)

Git Rebase
----------

Git rebase moves or replays commits onto a new base commit. It is often used to
update a feature branch with the latest changes from ``main`` while keeping a
linear history.

.. code-block:: bash

    git checkout feature/my-feature
    git fetch origin
    git rebase origin/main

Use rebase carefully on shared branches because it rewrites commit history.

Remote basics
-------------

- List remotes: `git remote -v`
- Add remote: `git remote add origin <url>`
- Fetch: `git fetch`
- Push a new branch: `git push -u origin feature/my-feature`

Common workflows
----------------

- Feature branching: create short-lived feature branches and open pull
  requests for review.
- Trunk-based: keep short-lived branches or work directly on the main
  branch with feature flags for large changes.

Tips
----

- Use small, atomic commits with clear messages.
- Use `.gitignore` to exclude build artifacts and sensitive files.
- Use `git log --oneline --graph --decorate` to visualize history.
- When collaborating, prefer `git pull --rebase` for a cleaner history
  (team policy dependent).

Basic Git Concepts Every Developer Should Know
----------------------------------------------

1. **Repository** - A project's tracked codebase with full version history.
2. **Commit** - A snapshot of your code at a specific point in time.
3. **Branch** - A parallel version of your codebase for isolated development.
4. **Merge** - Combines changes from one branch into another.
5. **Rebase** - Rewrites commit history to create a linear project history.
6. **HEAD** - A reference to the current checked-out commit in your repo.
7. **Detached HEAD** - When you're no longer on a branch, just viewing a specific commit.
8. **Staging Area (Index)** - Where changes are prepared before committing.
9. **Reset** - Moves HEAD and optionally unstages or deletes changes.
10. **Revert** - Creates a new commit that undoes the changes of a previous commit.
11. **Cherry-Pick** - Applies a specific commit from one branch onto another.
12. **Stash** - Temporarily saves uncommitted changes to switch context.
13. **Conflict** - Happens when Git can't automatically merge two changes.
14. **.gitignore** - Lists files and directories that Git should not track.
15. **Tag** - A named pointer to a specific commit (often used for releases).
16. **Remote** - A link to a repository hosted elsewhere (e.g., GitHub).
17. **Fetch vs Pull** - `fetch` downloads changes, `pull` does fetch + merge.
18. **Push** - Uploads your local commits to a remote repo.
19. **Fork** - Creates a personal copy of someone else's repo (common in open source).
20. **Upstream vs Origin** - `origin` is your remote, `upstream` is the original source (if forked).
21. **Blame** - Shows who last modified each line of a file.
22. **Bisect** - Finds the exact commit that introduced a bug via binary search.
23. **Worktree** - Allows multiple working directories from a single Git repo.
24. **Hooks** - Scripts that run automatically on Git actions (e.g., pre-commit).
25. **Reflog** - A history of where your HEAD and branches have pointed - a lifesaver for recovering lost work.

References
----------

- Official Git docs: https://git-scm.com/docs
- Pro Git book: https://git-scm.com/book/en/v2


- https://gitmastery.me/
- https://learngitbranching.js.org/
