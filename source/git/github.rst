======
GitHub
======

GitHub is a cloud-based developer platform built around Git, providing hosted
repository storage, team collaboration tools, automated continuous integration,
and code review workflows. While Git manages version history and snapshots locally
on your machine, GitHub acts as the centralized collaboration hub where teams
coordinate changes, track issues, review code, and publish releases.

Overview and Core Concepts
--------------------------

To collaborate effectively on GitHub, developers interact with several core
primitives:

.. list-table:: GitHub Core Concepts and Terminology
   :header-rows: 1
   :widths: 20 40 40

   * - Term
     - Definition
     - Role in Workflow
   * - **Repository (Repo)**
     - A project storage container tracking files, directories, and full commit
       history.
     - Acts as the single source of truth for project source code and metadata.
   * - **Commit**
     - An immutable cryptographic snapshot of files at a specific point in time.
     - Forms the building blocks of project revision history.
   * - **Branch**
     - An isolated line of development diverging from the canonical codebase.
     - Allows developers to build features or fix bugs without destabilizing
       the ``main`` branch.
   * - **Clone**
     - A complete local copy of a remote repository including all historical
       commits.
     - Created once on your machine with ``git clone`` to begin local work.
   * - **Fork**
     - A personal server-side duplicate of another user's or organization's
       repository on GitHub.
     - Enables open-source contributions without needing direct push privileges
       on the upstream project.
   * - **Push**
     - The operation of uploading local commits from your workstation to GitHub.
     - Publishes your changes for teammates to inspect, pull, or review in a PR.
   * - **Pull**
     - The operation of downloading remote commits and integrating them into your
       checked-out branch.
     - Keeps your local workspace synchronized with work completed by teammates.

Primary Uses of GitHub
~~~~~~~~~~~~~~~~~~~~~~

1. **Centralized and Distributed Backup**: Guarantees project source code is securely
   stored in the cloud with complete historical provenance.
2. **Asynchronous Team Collaboration**: Enables developers worldwide to review code,
   discuss architecture, and propose changes concurrently.
3. **Issue and Milestone Tracking**: Organizes bugs, user stories, and release
   sprints with integrated boards and status labels.
4. **Automated CI/CD Workflows**: Executes tests, linters, security audits, and
   deployment pipelines automatically on every commit through GitHub Actions.

.. _github-repository-management:

Repository Management, Settings, and README Architecture
--------------------------------------------------------

Every repository on GitHub combines administrative control settings with user-facing
documentation. Maintaining security, permission boundaries, and structured
onboarding documentation ensures projects remain maintainable over time.

.. figure:: assets/github-repository-management-and-readme.svg
   :alt: Two-panel layout comparing GitHub repository Web UI management controls (General settings, Collaborators, Branch Protection, Webhooks, and Danger Zone) on the left with a structured production README.md file anatomy (Badges, Overview, Features, Quickstart, Usage, and License) on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   Administrative repository controls (Web UI) alongside the structural anatomy of a production README.

Repository Settings in the Web UI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Repository administrators configure governance policies through the repository's
**Settings** tab:

.. list-table:: Critical Repository Settings (Web UI)
   :header-rows: 1
   :widths: 22 48 30

   * - Setting
     - Purpose and Governance Rule
     - Web UI Navigation
   * - **General & Metadata**
     - Define the repository name, descriptive summary, primary website URL,
       and search topics/tags to maximize discoverability.
     - **Settings → General**
   * - **Visibility**
     - Configure whether the repository is **Public** (visible to the world; required
       for free open-source workflows) or **Private** (restricted to designated
       collaborators).
     - **Settings → General → Danger Zone**
   * - **Collaborator RBAC**
     - Grant individual developers or organization teams access with granular
       permission levels: Read, Triage, Write, Maintain, or Admin.
     - **Settings → Collaborators**
   * - **Branch Protection**
     - Guard critical branches (such as ``main``) against direct pushes, force-pushes,
       and unreviewed code changes.
     - **Settings → Branches**
   * - **Webhooks**
     - Configure HTTP POST payloads dispatched to external services (such as
       CI/CD servers, Discord, or Slack) when repository events occur.
     - **Settings → Webhooks**
   * - **GitHub Pages**
     - Configure static web hosting served directly from an active branch
       or through automated continuous integration workflows. See
       :ref:`cicd-github-pages-frontend` for automated Vite and Tailwind v4 pipelines.
     - **Settings → Pages**
   * - **Danger Zone**
     - Perform sensitive lifecycle actions: change repository visibility, transfer
       ownership, archive the repository as read-only, or permanently delete it.
     - **Settings → General → Danger Zone**

Repository Remote CLI Commands
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Developers interact with remote repository bindings from their terminal using
these core commands:

.. list-table:: Remote Repository CLI Management
   :header-rows: 1
   :widths: 30 40 30

   * - Command
     - Purpose
     - Example
   * - ``git init``
     - Initialize a brand new local repository.
     - ``git init``
   * - ``git clone <url>``
     - Download an existing repository and all branches.
     - ``git clone https://github.com/user/repo.git``
   * - ``git remote -v``
     - List all configured remote URLs and fetch/push aliases.
     - ``git remote -v``
   * - ``git remote add <name> <url>``
     - Bind a remote endpoint to a shorthand alias (conventionally ``origin``).
     - ``git remote add origin https://github.com/user/repo.git``
   * - ``git remote set-url <name> <new>``
     - Update an existing remote URL (e.g. migrating from HTTPS to SSH).
     - ``git remote set-url origin git@github.com:user/repo.git``
   * - ``git remote remove <name>``
     - Disconnect a remote endpoint alias.
     - ``git remote remove origin``

.. _github-readme-structure:

Production README.md Anatomy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``README.md`` file serves as the front door and canonical specification of
your repository. A professional README should follow this structured blueprint:

1. **Header & Status Badges**: The project title, a single-sentence value
   proposition, and Shields.io status chips (build status, test coverage, package
   version, license).
2. **Overview**: A concise two-paragraph explanation of the problem the software
   solves, who it is designed for, and how it differs from alternatives.
3. **Key Features**: A bulleted breakdown of core technical capabilities and
   differentiators.
4. **Architecture & Tech Stack**: A summary of underlying languages, frameworks,
   runtimes, databases, and dependencies.
5. **Prerequisites & Installation**: Step-by-step instructions to clone the
   repository, install system dependencies, and configure environment variables.
6. **Usage & Code Examples**: Concrete execution commands, CLI flags, or API code
   snippets that allow developers to verify the application within minutes.
7. **Testing & Quality Assurance**: Commands to execute unit, integration, and
   linting test suites locally.
8. **Contributing Guidelines**: Links to ``CONTRIBUTING.md``, code review rules,
   and developer branch policies.
9. **License**: Explicit declaration of the open-source license governing reuse.

Reference README.md Template
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: markdown

   # Service Gateway API

   [![Build Status](https://img.shields.io/github/actions/workflow/status/acme/gateway/ci.yml?branch=main)](https://github.com/acme/gateway/actions)
   [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
   [![Version](https://img.shields.io/badge/version-1.2.0-green.svg)](https://github.com/acme/gateway/releases)

   A resilient, high-throughput reverse proxy and API routing gateway built with Go.

   ## Key Features

   - **Dynamic Route Discovery**: Configurable path routing with sub-millisecond latencies.
   - **Rate Limiting & Token Bucket**: In-memory token bucket rate limiting per API key.
   - **Observability**: Prometheus metrics and OpenTelemetry tracing out of the box.

   ## Installation & Quickstart

   Ensure Go 1.22+ and Docker are installed locally.

   ```bash
   # Clone the repository
   git clone https://github.com/acme/gateway.git
   cd gateway

   # Install dependencies and build binary
   make build

   # Start the gateway locally
   ./bin/gateway --config ./configs/local.yaml
   ```

   ## Configuration

   Copy `.env.example` to `.env` and configure required ports and upstream addresses:

   ```bash
   cp .env.example .env
   ```

   ## License

   Distributed under the MIT License. See `LICENSE` for details.

.. _github-collaboration:

Collaborative Project Management: Issues, Project Boards, and Peer Reviews
--------------------------------------------------------------------------

Collaborative software development requires synchronizing tasks across team
members, tracking bugs, and conducting rigorous code reviews before code is
merged to the production branch.

.. figure:: assets/github-collaboration-lifecycle.svg
   :alt: Five-stage collaborative development loop on GitHub: Issue Intake with labels and assignees, Project Board Kanban tracking, Feature Branch and Pull Request opening, Peer Code Review with diff comments and approvals, and Merge with automatic issue closure and branch cleanup.
   :align: center
   :width: 100%
   :class: topic-infographic

   Five-stage team collaboration feedback loop from issue intake to peer review and automated closure.

.. _github-collaborators:

Collaborator Access and Role-Based Permissions (RBAC)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To invite teammates to a repository:

1. Navigate to **Settings → Collaborators** on the GitHub web interface.
2. Click **Add people** and search by GitHub username or email address.
3. Select an appropriate role matching the team member's operational duties:

.. list-table:: GitHub Repository Permission Roles
   :header-rows: 1
   :widths: 16 42 42

   * - Role
     - Intended Use Case
     - Granted Permissions
   * - **Read**
     - Non-coding contributors, documentation reviewers, or external auditors.
     - Can view code, clone repository, open issues, and submit PRs from forks.
       Cannot push branches directly.
   * - **Triage**
     - Issue managers, project coordinators, and QA team members.
     - Can manage, label, close, and assign issues and pull requests without
       having write access to repository code.
   * - **Write**
     - Active software engineers and core team developers.
     - Can push to non-protected branches, open pull requests, and edit wiki pages.
   * - **Maintain**
     - Engineering leads and technical managers.
     - Can manage repository settings, configure branch protection, and manage
       collaborators without access to Danger Zone operations.
   * - **Admin**
     - Repository owners and infrastructure administrators.
     - Full control including repository deletion, visibility changes, and
       billing configuration.

Working with Issues
~~~~~~~~~~~~~~~~~~~

GitHub Issues track bugs, user feedback, enhancement requests, and architectural
tasks:

- **Creating an Issue**: Click **Issues → New issue**. Provide a descriptive title,
  reproduction steps, expected outcome, and error logs.
- **Labels**: Categorize tasks visually with standard badges (e.g. ``bug``,
  ``enhancement``, ``documentation``, ``good first issue``).
- **Assignees**: Assign ownership of the task to one or more collaborators to
  prevent duplicate effort.
- **Milestones**: Group related issues into a release milestone (e.g. ``v1.2.0``)
  to monitor sprint completion.

Working with Projects (Kanban Boards)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GitHub Projects (v2) provides customizable Kanban and roadmap views for agile
sprint planning:

- **Create a Board**: Navigate to **Projects → New project** and choose the **Board**
  template.
- **Standard Columns**: Organize workflow into explicit status columns:
  - ``To Do``: Prioritized backlog of issues ready for implementation.
  - ``In Progress``: Active tasks currently checked out on developer branches.
  - ``In Review``: Pull requests awaiting peer review and passing CI gates.
  - ``Done``: Merged and completed tasks.
- **Automated Workflows**: Configure built-in automation rules to move issue cards
  to ``In Progress`` when a branch is assigned, to ``In Review`` when a pull
  request is opened, and to ``Done`` when the PR is merged.

Interactive Code Review Process
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Peer code review maintains code quality, catches regression bugs, and shares
architectural context across the team:

1. **Review Diffs**: Open the pull request and navigate to the **Files changed**
   tab to inspect line-by-line unified diffs.
2. **Inline Comments**: Hover over any line number and click the blue ``+`` icon to
   leave focused inline commentary. Click **Start a review** to batch multiple
   comments into a single coherent submission.
3. **Review Verdicts**: Click **Review changes** in the top right to choose from
   three decisive signals:

   - **Approve**: Submit positive feedback confirming the code is production-ready.
   - **Request changes**: Submit mandatory feedback that explicitly blocks the PR
     from merging until the author pushes corrective commits.
   - **Comment**: Submit general inquiries, style notes, or non-blocking suggestions.

4. **Closing Linked Issues**: Include closing keywords in the PR description (such as
   ``Fixes #42`` or ``Closes #18``). When the pull request is merged into the
   repository's default branch, GitHub automatically resolves and closes the linked
   issue (see :ref:`github-issue-linking`).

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

.. _github-issue-linking:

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

.. _github-features-and-best-practices:

GitHub Platform Ecosystem and Operational Best Practices
--------------------------------------------------------

GitHub integrates a broad suite of software development and delivery tools.
Pairing these platform capabilities with rigorous engineering hygiene guarantees
that repositories remain secure, maintainable, and easy for new team members to
navigate.

.. figure:: assets/github-features-and-best-practices.svg
   :alt: Two-panel landscape diagram comparing GitHub core ecosystem features (Issues, Pull Requests, Actions CI/CD, Projects, Discussions, GitHub Pages, Wiki, and Security) on the left with seven production version-control best practices (Atomic commits, branch naming, gitignore hygiene, code review gates, frequent syncing, branch pruning, and 2FA authentication) on the right.
   :align: center
   :width: 100%
   :class: topic-infographic

   GitHub platform feature matrix paired with seven production operational best practices.

The Eight Pillars of the GitHub Ecosystem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: GitHub Platform Capabilities
   :header-rows: 1
   :widths: 20 40 40

   * - Feature
     - Primary Capability
     - Operational Value
   * - **Issues**
     - Track defects, feature requests, architectural tasks, and enhancements.
     - Centralizes project scope, enables triage with labels, and assigns ownership.
   * - **Pull Requests**
     - Propose, discuss, and review code changes with line-by-line unified diffs.
     - Acts as the quality gate preventing regressions before code enters ``main``.
   * - **GitHub Actions**
     - Native continuous integration and continuous deployment (CI/CD) pipelines.
     - Automates testing, container builds, security scans, and production deployments.
   * - **Projects (Kanban)**
     - Customizable sprint boards, roadmaps, and automated status syncing.
     - Provides engineering managers and developers real-time delivery visibility.
   * - **Discussions**
     - Open community message boards, RFC proposals, and Q&A threads.
     - Separates conversational exploration from actionable work tickets in Issues.
   * - **GitHub Pages**
     - Static website hosting directly from a Git branch or automated Actions pipeline.
     - Hosts documentation sites, client-side SPAs, and design libraries. See :ref:`cicd-github-pages-frontend`.
   * - **Wiki**
     - Git-backed long-form markdown documentation and knowledge base.
     - Stores developer runbooks, deployment playbooks, and onboarding guides.
   * - **Security Suite**
     - Dependabot dependency alerts, CodeQL static analysis (SAST), and Secret Scanning.
     - Automatically intercepts exposed API tokens and vulnerable dependencies before release.

Seven Operational Best Practices for Git & GitHub
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Write Atomic, Semantic Commit Messages**:
   Follow the Conventional Commits specification. Prefix commits with a clear type
   (``feat:``, ``fix:``, ``docs:``, ``refactor:``, ``test:``) and isolate one logical
   change per commit. This makes git bisect, cherry-picking, and rollbacks trivial.

2. **Adopt Descriptive Branch Naming Conventions**:
   Use structured, hyphen-separated branch names indicating the branch purpose:
   ``feature/user-auth``, ``bugfix/cart-race-condition``, or ``docs/api-reference``.
   Avoid generic labels such as ``patch`` or ``test``.

3. **Maintain Modular Repository Organization**:
   Structure your codebase into clear boundaries (e.g. ``src/``, ``tests/``,
   ``docs/``, ``configs/``, ``scripts/``). A clean directory hierarchy prevents
   merge conflicts and helps automated tooling locate target files.

4. **Enforce Mandatory Code Review Gates**:
   Never push directly to the ``main`` branch. Protect default branches with rule
   sets that require at least one peer approval and passing automated CI status checks
   before merging.

5. **Maintain Disciplined .gitignore Hygiene**:
   Ensure virtual environments (``.venv/``), dependencies (``node_modules/``),
   compiled binaries, system metadata (``.DS_Store``), and secret configuration files
   (``.env``) are never committed to version control. Check patterns with
   ``git check-ignore -v <path>``.

6. **Synchronize Frequently with Upstream**:
   Avoid long-lived branches that drift from ``main``. Pull and rebase frequently
   using ``git pull --rebase origin main`` to resolve integration conflicts early
   while code is still fresh in mind.

7. **Harden Account and Repository Security**:
   Mandate Two-Factor Authentication (2FA) across all repository contributors. Use
   hardware security keys or authenticator apps, and sign commits cryptographically
   using SSH or GPG keys to guarantee commit authenticity.

.. _github-cheat-sheet:

GitHub Quick Reference Cheat Sheet
----------------------------------

This quick reference consolidates the most frequent Git CLI operations, remote
synchronization commands, and GitHub Web UI shortcuts:

.. list-table:: Essential Git & GitHub Command Matrix
   :header-rows: 1
   :widths: 22 28 50

   * - Domain
     - Command / Action
     - Description and Syntax
   * - **Basic Setup**
     - ``git config --global user.name "Name"``
     - Configure commit author name globally.
   * - 
     - ``git config --global user.email "email"``
     - Configure commit author email matching your GitHub account.
   * - 
     - ``git --version``
     - Verify installed Git binary version.
   * - **Repositories**
     - ``git init``
     - Initialize a brand new Git repository in the current directory.
   * - 
     - ``git clone <url>``
     - Clone remote repository to local workstation.
   * - 
     - ``git status``
     - Inspect untracked, modified, and staged files.
   * - 
     - ``git add <file>`` (or ``git add .``)
     - Stage changes into the index for the next commit.
   * - 
     - ``git commit -m "<message>"``
     - Record staged snapshot in local commit history.
   * - **Branching**
     - ``git branch``
     - List local branches (``*`` indicates active branch).
   * - 
     - ``git switch -c <name>``
     - Create and immediately checkout a new branch (modern equivalent of ``git checkout -b``).
   * - 
     - ``git switch <name>``
     - Switch working tree to an existing branch.
   * - 
     - ``git merge <branch>``
     - Merge specified branch into the currently checked-out branch.
   * - 
     - ``git branch -d <name>``
     - Delete a merged branch safely (refuses if unmerged).
   * - 
     - ``git branch -D <name>``
     - Force-delete a branch regardless of merge status.
   * - **Remotes**
     - ``git remote -v``
     - View configured remote repositories and URLs.
   * - 
     - ``git remote add origin <url>``
     - Add a new remote alias pointing to GitHub.
   * - 
     - ``git remote set-url origin <url>``
     - Update the URL of an existing remote.
   * - 
     - ``git remote remove origin``
     - Disconnect and remove a remote repository alias.
   * - 
     - ``git push -u origin <branch>``
     - Push commits and bind upstream tracking reference.
   * - 
     - ``git pull --rebase origin <branch>``
     - Fetch remote commits and replay local work cleanly on top.
   * - 
     - ``git fetch --prune origin``
     - Download remote state and purge stale tracking references.
   * - **GitHub Web UI**
     - **Settings → General**
     - Configure project name, description, and website URL.
   * - 
     - **Settings → Collaborators**
     - Invite developers and assign RBAC roles (Read, Write, Admin).
   * - 
     - **Settings → Branches**
     - Enforce branch protection rules and required pull request reviews.
   * - 
     - **Settings → Webhooks**
     - Connect repository events to external web services.
   * - 
     - **Settings → Pages**
     - Deploy static documentation sites from repository branches.
   * - 
     - **Settings → Danger Zone**
     - Toggle repository visibility (Public/Private), transfer, or delete.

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
