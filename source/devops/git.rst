Git
===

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

    git clone <repo-url>

**03. git status**

Shows the state of your working directory and staging area, displaying
modified files and changes ready to be committed.

.. code-block:: bash

    git status

**04. git add**

Adds changes in your working directory to the staging area, preparing
them for the next commit.

.. code-block:: bash

    git add <file>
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

    git push origin <branch>

**07. git pull**

Downloads the latest commits from a remote repository and merges them
with your local branch.

.. code-block:: bash

    git pull origin <branch>

**08. git branch**

Lists, creates, renames, or deletes branches in your local repository.
A branch is a pointer to a specific commit.

.. code-block:: bash

    git branch              # list branches
    git branch <branch>     # create branch
    git branch -d <branch>  # delete branch

**09. git checkout**

Switches your working directory to a different branch or commit,
discarding any uncommitted changes.

.. code-block:: bash

    git checkout <branch>
    git checkout -b <branch>  # create and switch

**10. git merge**

Combines the changes from one branch into another branch, creating a new
commit if there are no conflicts.

.. code-block:: bash

    git merge <branch>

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

References
----------

- Official Git docs: https://git-scm.com/docs
- Pro Git book: https://git-scm.com/book/en/v2
