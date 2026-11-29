.. _ai-coding-agent-workflows:

Coding Agent Workflows and Repository Safety
============================================

Coding agents can search a repository, edit files, run commands, and prepare
changes for integration. Treat each run as work from a contributor whose
actions need a defined scope and review. A fast response or a green test run
does not establish that the change is correct or safe.

For agent architecture and tool permissions, see :doc:`agents`. This guide
covers the repository-specific controls around coding-agent work. Use
:doc:`../git/index` for Git commands and pull request workflows, and
:doc:`../software_testing/index` for test design.

.. figure:: assets/coding-agent-repository-safety.svg
   :alt: A repository work boundary allows edits to named source and test paths while keeping secret files outside the agent workspace. The resulting diff and isolated test evidence pass through human review. Fork pull requests use restricted CI, and privileged workflows do not execute untrusted code.
   :align: center
   :width: 100%
   :class: topic-infographic

   Scope the workspace, inspect independent evidence, and gate integration.

Define a bounded task and workspace
-----------------------------------

Give the agent a concrete outcome, acceptance criteria, and the paths it may
read or change. Name files or directories that require a separate decision,
such as deployment configuration, database migrations, lockfiles, or release
workflows. Whether those paths are allowed depends on the task; they are not
automatically safe or unsafe.

Check the working tree before starting so existing work is preserved:

.. code-block:: bash

   git status --short
   git diff --stat

Use a task branch or isolated worktree when the repository workflow supports
it. A prompt can describe boundaries, but tool permissions and filesystem
isolation enforce them. Grant only the read and write access the task needs.
Ask the agent to stop and report when it discovers necessary work outside the
approved scope.

Keep credentials out of the agent context
-----------------------------------------

Do not paste API keys, passwords, access tokens, or private keys into prompts,
source files, logs, or generated examples. Keep runtime credentials in an
approved secret manager or protected environment configuration. Exclude local
secret files such as ``.env`` from version control, and use a sanitized
``.env.example`` to document required variable names.

An ignore rule prevents accidental tracking; it does not prevent a tool with
filesystem access from reading the file. Keep secret files outside the agent's
available workspace when possible, and do not provide production credentials
to code or tests from an untrusted change. If a credential is exposed, revoke
or rotate it; deleting the line from a later commit does not invalidate it.
See :doc:`../devops/security` for broader secret management guidance.

Review the complete change
--------------------------

Read the actual diff before committing, pushing, or merging. Check that every
changed file belongs to the task, the implementation follows existing project
conventions, and the result does not add unsafe dependencies, weaken access
checks, expose personal data, or silently change a public contract. Inspect
test and workflow changes with the same care as application code.

.. code-block:: bash

   git status --short
   git diff --check
   git diff --stat
   git diff -- path/to/changed-file
   git diff --cached

Stage only intended files and inspect the staged diff before committing. A
local commit records a snapshot; a push changes shared remote state. Do not
let an agent force-push, rewrite shared history, merge, publish a release, or
deploy unless that action is explicitly part of the task and its consequences
are understood. See :doc:`../git/github` for pull request review and merge
controls.

Use tests as independent evidence
---------------------------------

Start from the requested behavior and its acceptance criteria. Run the
relevant checks in an environment that cannot modify production data or call
production services. Review the command and configuration first: test suites
can execute application code, connect to services, or perform writes.

Treat tests as part of the change when behavior needs to change. Add or update
the relevant cases to express the intended behavior, then inspect those test
edits for deleted cases, weaker assertions, or changed fixtures unrelated to
the task. Do not accept a passing result as sufficient if the agent changed
the checks that were meant to detect a regression. Record which commands ran
and whether they passed; do not report checks that were not run.

Protect CI from untrusted pull request code
-------------------------------------------

Treat code and workflow files from an external pull request as untrusted input.
GitHub's ``pull_request`` workflows for forked pull requests use restricted
permissions by default, but repository or organization settings can change
those restrictions. Check the effective policy, minimize ``GITHUB_TOKEN``
permissions, and use isolated, disposable runners for code execution.

The ``pull_request_target`` event runs in the base repository's security
context and can receive a write-capable token. Use it only for carefully
bounded metadata tasks, such as labeling or triage. Never check out, fetch, or
execute code or artifacts from the pull request in a privileged job. Keep
secret-bearing deployment jobs behind trusted branch and approval conditions.
Read GitHub's `secure use reference
<https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target>`__
and `workflow events reference
<https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows>`__
before changing a repository's trigger or permission policy.

A repeatable change workflow
----------------------------

Use this sequence for a coding-agent task, adapting the checks to the project:

1. **Scope:** State the outcome, acceptance criteria, allowed paths, and
   actions that need human approval.
2. **Audit:** Inspect the current branch, working tree, relevant code, and
   existing test commands before editing.
3. **Design:** Choose the smallest change that satisfies the criteria; call
   out data migrations, dependency changes, and public contract changes.
4. **Develop:** Make focused edits and keep unrelated files untouched.
5. **Check and test:** Run relevant formatting, static checks, and tests in an
   appropriately isolated environment.
6. **Review and document:** Inspect the full diff and test output; update user
   or operator documentation when behavior or operation changes.
7. **Synchronize:** Commit or push only the reviewed files and only when the
   task authorizes that step. Recheck the remote branch and pull request state.
8. **Debug:** For a failure, capture the exact output, form one diagnosis,
   change the smallest relevant part, and rerun the affected checks.

If a boundary, test result, or required permission is unclear, stop at that
point and report what is missing instead of guessing.

Related topics
--------------

* :doc:`AI Agents and Reusable Skills <agents>` explains agent loops,
  permissions, human review, and execution sandboxes.
* :doc:`Practical AI Workflows <practical_ai_workflows>` covers handoffs and
  verification across tools.
* :doc:`Git <../git/index>` and :doc:`GitHub <../git/github>` cover local
  history, collaboration, pull requests, and merge controls.
* :doc:`Software Testing <../software_testing/index>` covers test levels and
  verification strategies.
