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

Basic workflow
--------------

- Initialize a repository: `git init`
- Clone a remote repo: `git clone <url>`
- Check status: `git status`
- Stage changes: `git add <file>` or `git add -A`
- Commit: `git commit -m "message"`
- Push: `git push origin <branch>`
- Pull: `git pull`

Branching
---------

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
