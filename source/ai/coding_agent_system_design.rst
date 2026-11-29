.. _ai-coding-agent-system-design:

AI Coding Agent System Design
=============================

An AI coding agent product combines a model with repository context, an
orchestration runtime, tools, an execution environment, and a review interface.
This guide focuses on how those parts fit together for autocomplete, coding chat,
and multi-step code changes. For the general agent loop, see :doc:`agents`; for
repository permissions, secret handling, and pull request controls, see
:doc:`coding_agent_workflows`.

Interaction patterns and their constraints
------------------------------------------

The user experience determines the latency, context, and control requirements.
A product may offer one pattern or combine several:

.. list-table::
   :header-rows: 1
   :widths: 18 37 45

   * - Pattern
     - Typical work
     - Design priority
   * - Inline completion
     - Suggest a small continuation near the cursor.
     - Low perceived latency, relevant local context, and easy dismissal.
   * - Coding chat
     - Explain code or propose a focused change in conversation.
     - Clear references to files and symbols, with explicit user control over edits.
   * - Agent task
     - Inspect multiple files, make a change, and run selected commands.
     - Bounded execution, useful progress updates, recoverable state, and reviewable output.

Treat these as different workload classes. An agent task can take longer and use
more context than a cursor completion, so it should not be forced through the
same request path or latency target.

Architecture and trust boundaries
---------------------------------

A useful conceptual layout separates product orchestration from the workspace
where model-requested code actions run:

.. code-block:: text

   IDE, editor, or terminal
       -> product session and identity
       -> repository context and retrieval
       -> agent harness: model calls, state, tool routing, limits
       -> isolated workspace: search, read, patch, and approved commands
       -> diff, command results, and progress returned for user review

   product services: policy, credentials, audit events, usage, and recovery

The model proposes a tool action. The host runtime checks the request against
current permissions and executes it through a tool; model instructions alone do
not grant file, shell, network, or credential access. Keep policy decisions,
identity, billing, and audit records in trusted application services. Give the
execution workspace only the files, commands, network access, and short-lived
credentials its task needs. The exact split varies by product and deployment.

For examples of this separation, see the `OpenAI Agents API architecture guide
<https://developers.openai.com/api/docs/guides/agents-api/architecture>`__ and
`Sandbox Agents guide
<https://developers.openai.com/api/docs/guides/agents/sandboxes>`__. They
illustrate implementation choices rather than a universal architecture.

Selecting repository context
----------------------------

Sending an entire repository with every request is slow, costly, and may expose
unrelated data. Build a task-specific context from signals such as:

* the user request, selected code, cursor location, and open files;
* project instructions and relevant language or build configuration;
* search results, imports, symbol references, diagnostics, and recent changes;
* prior tool results needed to continue the current task.

For inline completion, prefer a small, fresh context around the cursor and
cancel or ignore responses that arrive after the user has moved on. Some models
support fill-in-the-middle inputs, which can use code before and after the
cursor. For multi-file work, combine exact text or symbol search with semantic
retrieval when it helps discover related code, then read the current files
before editing. Keep repository indexes tied to a known revision and refresh
them when files change. Apply repository ignore rules and product privacy policy
before indexing or sending content to a model.

Bounded edit and feedback cycle
-------------------------------

A practical code-change path is:

1. Record the task, repository revision, and allowed workspace.
2. Search and read the smallest useful set of files; report uncertainty when
   requirements or ownership are unclear.
3. Produce focused patches and keep a recoverable diff as the source of truth.
4. Run only commands allowed for this task in the isolated workspace.
5. Return concise progress, relevant output, the diff, and checks actually run.
6. Let the user inspect, accept, revise, or discard the proposed change.

Command output is evidence for the next decision, not proof that the change is
correct. Bound tool calls, runtime, and cost; stop on permission boundaries or
repeated failures. A model retry should respond to new information rather than
repeat the same unsuccessful action. See :doc:`ai_engineering_concepts/prompt_injection_security`
for layered tool controls, and :doc:`coding_agent_workflows` for repository
isolation, diff review, and CI boundaries.

Scaling, cost, and quality
--------------------------

Scale each interaction path according to its workload. For completion, debounce
rapid edits, cancel stale requests, cap context size, and prioritize the first
useful suggestion. For agent tasks, queue work when capacity is limited, cap
concurrent runs, and enforce per-task time, step, and token budgets. Attribute
model and execution costs to sessions so expensive runs can be identified.

Evaluate more than suggestion acceptance. Acceptance is useful product feedback,
but it does not establish correctness and can vary by task and user. Combine it
with representative task-completion evaluations, independent checks such as
builds or targeted tests, reviewer findings, regressions, latency, and cost.
Track results by task type and model or runtime version so a change in one path
does not hide a regression in another. See :doc:`evaluation_and_observability`
for evaluation and tracing practices.

Worked task path
----------------

For a report that an application crashes when an empty CSV is uploaded, the
agent can locate the upload handler and parser, read the relevant validation and
test code, propose a narrow patch, and run an allowed targeted check. It then
shows the changed files and command result. The user can review the diff and
decide whether to keep it. The agent does not need unrestricted access to every
repository file, production data, or deployment credentials to complete this
task.

Further reading
---------------

* :doc:`AI Agents <agents>` — reusable agent loops, state, tools, and controls.
* :doc:`Coding Agent Workflows and Repository Safety <coding_agent_workflows>` —
  workspace scope, credentials, review, and CI.
* :doc:`Prompt Engineering <prompt_engineering>` — instruction and context design.
* `GitHub Copilot agent mode <https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode>`__ — one product-specific example of an agent that edits files and runs commands under user review.
