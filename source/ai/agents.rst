.. _ai-agents-page:

AI Agents and Reusable Skills
==============================

An autonomous AI agent uses a model to interpret a goal, choose among available
actions, and work toward a result. This page covers agent architecture, the
agent loop, planning, tool use, memory, human-in-the-loop controls, multi-agent
coordination, autonomy levels, reusable skills, and design trade-offs.

For retrieval-augmented agents and multi-agent federation, see :doc:`agentic_rag`.
For agent communication protocols (AG-UI, Function Calling, MCP, A2A), see
:doc:`agent_protocols/index`. For how autonomous agents fit into the broader
continuum of artificial intelligence, see :doc:`ai_paradigms`.
For implementation with explicit graph state, conditional routes, and resumable
execution, see the :doc:`LangGraph Guide <langgraph/index>`.

Prompt, context, harness, and loop engineering describe different parts of an
AI system. Prompt engineering specifies the instructions for a model call;
context engineering selects the information supplied with those instructions;
the harness implements the surrounding runtime; and loop engineering governs
how repeated actions use feedback and stop.

.. figure:: assets/ai-engineering-scopes.svg
   :alt: A model call receives instructions shaped by prompt engineering and selected task information shaped by context engineering. The host harness executes approved tools and checks results, while loop engineering uses those results to continue, revise, ask for input, or stop.
   :align: center
   :width: 100%
   :class: topic-infographic

   Prompt and context shape each model call; the harness and loop govern execution across calls.

.. figure:: assets/ai-agent-core-anatomy.svg
   :alt: An agent combines a model with task state, planning, tool execution, and feedback from the environment.
   :align: center
   :width: 100%
   :class: topic-infographic

   A simplified view of an agent's model, state, and tool loop.

.. _ai-reusable-skills:

Reusable AI Skills
------------------

Some AI agent platforms use the term **skill** for a reusable way of completing
a task. A skill can package:

- Task instructions and decision rules
- Examples of expected input and output
- Reference material or templates
- Optional scripts, reference files, and templates
- Validation and completion checks

Skills make repeated work more consistent and keep specialized guidance out of
one-off prompts. Saving a skill packages guidance; it does not train the model
or guarantee that the procedure will work on every input. Platforms differ in
how they discover, load, and execute skills. The `Agent Skills specification
<https://agentskills.io/specification>`__ defines a portable format for
supporting tools; it is separate from a tool-connection protocol such as MCP.
The skill format does not grant access to tools, files, or services. The host
decides which capabilities are available and enforces their permissions.

MCP and skills solve different problems. MCP standardizes access to external
tools and data, while a skill describes how an agent should perform a type of
work. A skill may use one or more MCP tools.

.. figure:: assets/agent-skills-package-runtime.svg
   :alt: A reusable skill directory centers on SKILL.md and may include references, scripts, and assets; the host loads relevant instructions into an agent runtime while retaining control of tools and permissions.
   :align: center
   :width: 100%
   :class: topic-infographic

   A skill packages a procedure; the host runtime supplies its execution boundary.

Build a skill from a checked procedure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Complete a representative task and identify which instructions are stable.
2. Define when the skill applies, required inputs, and the expected artifact.
3. Record the procedure, tool boundaries, missing-input behavior, and checks.
4. Include useful examples, templates, or scripts rather than repeated prose.
5. Test a normal input, a missing-input case, and a case outside its scope.
6. Version the procedure and update it when failures expose a missing rule.

For example, a proposal-comparison skill might require proposal files and
an approved requirements list, then produce a table with source pages,
unknowns, and a recommendation. It should not treat permission to compare
proposals as permission to contact vendors or buy a service.

The following is an illustrative file for hosts supporting Agent Skills;
installation locations and tool availability remain host-specific:

.. code-block:: markdown

   ---
   name: compare-proposals
   description: Compare supplied vendor proposals against an approved requirements list.
   ---

   # Compare proposals

   Require the proposal files and requirements list before comparison.
   Extract each relevant claim with its source filename and page.
   Produce a requirement-by-vendor table; mark missing evidence as unknown.
   Recalculate quoted totals from their line items and flag discrepancies.
   Check that every recommendation follows from the recorded evidence.
   Preserve inputs and return the comparison for review; do not contact vendors.

Keep changing facts in reference files or task inputs. Keep credentials out
of the skill. Inspect any scripts and dependencies before running a skill
from an external source.

See `Anthropic's Agent Skills explanation
<https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills>`__
for progressive loading of instructions and supporting files, and
`OpenAI's skills and plugins guide
<https://learn.chatgpt.com/docs/skills-and-plugins>`__ for that product's
packaging terminology. Use :doc:`practical_ai_workflows` to place a skill
inside a larger workflow.

.. _ai-agents:

AI Agents
---------

An AI agent is an application that uses a model to interpret a goal, choose
among available actions, and work toward a result. The application may combine
the model with instructions, tools, memory or task state, orchestration, and
guardrails. **Agentic AI** describes systems that use some of these capabilities
to complete tasks with varying degrees of autonomy.

The term *agent* is used differently across products and frameworks. A useful
distinction is between a fixed workflow, where application code controls the
steps, and an agent, where the model chooses what to do next. Many applications
combine both patterns. Reliable systems also engineer the action loop, feedback,
and stopping rules rather than treating repeated model calls as sufficient.

Chat interface and agentic system
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A chat interface describes how a user interacts with an application. It does
not by itself show whether the application is an agent. A chat application may
only return text, while an agentic system may use a chat interface, a background
job, or another entry point.

.. list-table:: Typical differences
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Chat-oriented application
     - Agentic system
   * - Input and output
     - Usually answers a request with text or structured data.
     - Works toward a goal and may return a result, a report, or a request for more information.
   * - Actions
     - May not have access to external actions.
     - Can request approved tools; the host application validates and executes them.
   * - State
     - Often uses the current conversation.
     - May also track task progress and retrieve or store other information.
   * - Control flow
     - Usually handles one request at a time.
     - May repeat model and tool steps until a defined stopping condition is met.

These are common patterns, not strict categories. A chatbot can use tools, and
an agent can be limited to a predictable workflow.

Autonomy spectrum
~~~~~~~~~~~~~~~~~

Autonomy is a design choice, not a single standard rating. This spectrum is a
teaching aid; the boundaries vary by product and task.

.. list-table:: Illustrative levels of autonomy
   :header-rows: 1
   :widths: 12 28 60

   * - Level
     - Pattern
     - What the system does
   * - 0
     - Prompt
     - Generates an answer from the supplied request and context. A person decides what to do with it.
   * - 1
     - Assistant
     - Suggests a next step or prepares a tool request, but a person or fixed application flow controls the action.
   * - 2
     - Workflow
     - Runs a predefined sequence of model calls and application steps. Branches may be selected using rules or model output.
   * - 3
     - Agent
     - Selects among available tools or next steps, receives the results, and continues within explicit limits.
   * - 4
     - Long-running agent
     - Carries task state across multiple steps or sessions and may check its work. It still needs a defined scope, budget, permissions, and escalation path.

Choose the least complex pattern that meets the task requirements. More
autonomy can increase flexibility, but it can also add latency, cost, and
operational risk.

Agent building blocks
~~~~~~~~~~~~~~~~~~~~~

An agent commonly combines these components:

* **Model**: Interprets the current input and produces a response, structured
  output, or request to use a tool.
* **Instructions**: Describe the task, constraints, available information, and
  expected output. Instructions guide behavior but do not replace application
  checks or access controls.
* **Tools**: Let the application retrieve information or perform an operation
  through a defined interface. The model requests a tool call; the host
  application decides whether and how to execute it.
* **Memory and state**: Preserve the current conversation, task progress, and
  selected information needed later. Storing information does not train or
  change the model itself.
* **Orchestration**: Manages model calls, tool execution, state updates,
  retries, handoffs, limits, and completion.
* **Guardrails**: Enforce boundaries through validation, permissions, output
  checks, approval steps, and other application controls.

The exact architecture depends on the task. A short, read-only lookup may need
only a model, one search tool, and a clear stopping rule. A longer workflow may
also need durable state, checkpoints, monitoring, and human review.

An agent's **role and purpose** are part of its instructions and application
configuration. They clarify the task and boundaries, but do not create new model
capabilities, grant tool access, or replace permission checks in the host.

Agent loop
~~~~~~~~~~

The agent loop connects the user's goal to model decisions and application
actions:

1. **Observe** the request, current task state, relevant context, and available
   tool results.
2. **Decide** whether to answer, ask for clarification, or request an action
   through a tool.
3. **Act** by returning a response or asking the host application to call a
   selected tool.
4. **Validate and execute** the tool request in the host application, then add
   the result to the task state.
5. **Continue or stop** based on the updated state, task limits, and completion
   criteria.

In shorthand, this is **perceive → decide → act → observe**. The host
application owns tool execution and should enforce permissions even when the
model requests an action.

Define stopping conditions before running a loop. Stop when the goal is met,
the model needs information from the user, an error cannot be recovered from,
a permission boundary is reached, or a step, time, or cost limit is hit.
Escalate to a person when a decision requires authorization or judgment outside
the agent's scope.

.. _ai-agent-loop-engineering:

Loop Engineering
~~~~~~~~~~~~~~~~

In this guide, **loop engineering** means designing the control logic around
repeated agent actions: how task state is updated, how feedback is checked,
when a step may be retried, and when the run must stop or ask for help. A loop
that repeats the same failed action without learning from its result is not
self-correcting.

.. figure:: assets/agent-loop-engineering.svg
   :alt: Bounded agent run: define a goal and success check, perform an approved action, inspect its result, then return a verified answer, revise a recoverable step within limits, ask for input or approval, or stop with the failure explained.
   :align: center
   :width: 100%
   :class: topic-infographic

   Feedback is useful only when it changes the next decision or confirms completion.

Design each step with an observable postcondition, then apply explicit control
rules:

* Set step, time, and cost budgets before execution; record enough state and
  tool output to explain a retry or handoff.
* Retry only when the failure is understood and the next attempt changes a
  relevant input or action. Use idempotent operations where available.
* Re-check permissions before each consequential action. Tool output or page
  content cannot authorize the next step.
* Return a verified result on success; ask for missing information or approval
  when required; otherwise stop and report the specific blocker.

For a coding agent, this means checking the changed file and test output after
each edit, correcting a diagnosed failure, and stopping when the requested
checks pass or a bounded recovery path is exhausted.

.. _ai-agent-planning:

Planning and adaptation
~~~~~~~~~~~~~~~~~~~~~~~

**Planning** breaks a high-level goal into smaller, verifiable steps and adjusts
the remaining work as intermediate tool results or failures arrive. Rather than
hoping a single prompt solves a complex problem, the application and model
structure how steps are chosen and revised.

.. list-table:: Common agent planning patterns
   :header-rows: 1
   :widths: 24 38 38

   * - Pattern
     - How it works
     - Best fit and trade-offs
   * - Interleaved reasoning and acting (ReAct)
     - Decide one step, invoke a tool, inspect the observation, and choose the next step dynamically.
     - Exploratory debugging, research, and tasks where early outputs determine later steps.
   * - Plan-and-execute
     - Generate an explicit multi-step plan first, execute steps sequentially or in parallel, and revise the plan when results diverge.
     - Structured, multi-stage workflows where upfront visibility, progress tracking, or review matters.
   * - Reflection and verification
     - Evaluate an intermediate draft, test failure, or tool output against acceptance criteria before proceeding.
     - Catching syntax, coverage, or formatting mistakes early; adds extra model turns.

.. figure:: assets/agentic-loop-react-mcp.svg
   :alt: Architecture diagram illustrating the autonomous agentic loop featuring short and long-term memory, the ReAct thought-action-observation reasoning cycle, Model Context Protocol integration, and human-in-the-loop safety controls.
   :align: center
   :width: 100%
   :class: topic-infographic

   Agentic AI loops cycle through thoughts, actions (tool calling), and observations until goals are completed.

The ReAct Reasoning Loop
~~~~~~~~~~~~~~~~~~~~~~~~

In the **ReAct (Reasoning + Acting)** pattern, a model alternates between
reasoning and actions, using tool observations to decide what to do next. The
application may keep reasoning private and expose only a concise decision or
action summary:

1. **Thought:** The system evaluates its current state and missing information; implementations need not expose private reasoning to the user.
2. **Action:** The agent selects a registered tool and generates structured input arguments matching its JSON schema.
3. **Observation:** The host executes the tool within its configured boundary and returns the output to the agent's context.

.. code-block:: python

   import json
   from typing import Dict, Any, List

   def execute_agent_step(goal: str, scratchpad: List[Dict[str, Any]], tool_registry: Dict[str, Any]) -> str:
       system_prompt = f"""You are an autonomous agent solving: {goal}
   Available Tools: {list(tool_registry.keys())}
   Respond in JSON with format:
   {{"decision_summary": "brief action rationale", "action": "tool_name", "action_input": {{...}}}}
   or {{"decision_summary": "brief completion note", "final_answer": "completed solution"}}
   """
       # In practice: Call LLM API with system_prompt and current scratchpad history
       action_payload = {
           "decision_summary": "Query the database for Q3 revenue.",
           "action": "run_sql",
           "action_input": {"query": "SELECT SUM(amount) FROM sales WHERE quarter = 'Q3';"}
       }

       if "final_answer" in action_payload:
           return action_payload["final_answer"]

       # Execute tool securely
       tool_name = action_payload["action"]
       tool_fn = tool_registry[tool_name]
       observation = tool_fn(**action_payload["action_input"])

       # Append step to scratchpad and recurse until finished
       scratchpad.append({
           "thought": action_payload["thought"],
           "action": tool_name,
           "observation": observation
       })
       return f"Observed: {observation}"

To keep planning reliable in production:

* **Keep plans revisable:** Treat an initial plan as a working hypothesis, not a
  rigid script. Replan when a tool returns unexpected data, missing records, or
  an error.
* **Pair reflection with deterministic checks:** Use unit tests, linters, schema
  validators, or read-back queries to verify progress rather than relying on
  model self-critique alone.
* **Bound planning overhead:** Cap total steps, replanning retries, and token
  budgets so the agent cannot loop indefinitely when a sub-task is impossible.

.. legacy-anchor:: workflow-or-agent

Workflow and Agent Selection
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Choosing a control pattern
   :header-rows: 1
   :widths: 18 41 41

   * - Design choice
     - Fixed workflow
     - Agent
   * - Next step
     - Application code defines the sequence.
     - The model selects a next step from the task state and available choices.
   * - Best fit
     - The task is well understood and the path is predictable.
     - The task needs flexible decisions based on changing results.
   * - Testing
     - Individual steps and expected paths are easier to reproduce.
     - Evaluate representative scenarios, tool failures, limits, and unexpected outputs.
   * - Trade-off
     - More predictable, but less adaptable to unanticipated cases.
     - More adaptable, but can require more model calls, time, and monitoring.

Start with a direct model call or a fixed workflow when it is sufficient. Add a
model-directed loop only when it improves results enough to justify the extra
complexity.

.. _agent-publishing-workflow:

A bounded workflow with an agent step
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A team preparing release notes can define most of the process in advance.
Ordinary code loads the approved change log, groups entries by component, and
checks that each included change belongs to the release. A model drafts
summaries. Give an agent a narrow role if ambiguous entries need a variable
number of searches through approved issue records.

When a search returns no supporting evidence, record that entry as unresolved
and send it to a reviewer with its source link. Keep exact issue identifiers
and review status in checkpoint state so a resumed run can pick up where it
paused. Keep a separate index for searchable documentation and fetch small
excerpts on demand. Long tool logs may be summarized after retaining the
evidence required to explain a decision.

Evaluate the workflow with releases that contain no changes, incomplete
issues, and conflicting descriptions. Check evidence coverage, whether the
agent stopped at the right time, and whether reviewers received enough
information to decide. Publishing happens after the workflow records approval
for the current revision. See :doc:`evaluation_and_observability` and the
`agent workflow evaluation guide <https://developers.openai.com/api/docs/guides/agent-evals>`__.

LLMs as the reasoning engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The model interprets instructions and context and proposes the next response
or action. It can be useful for language understanding and decisions over
unstructured input, but its output is not proof that a fact is true or an action
is safe. Validate important facts and enforce sensitive permissions in the
application.

Several model concepts affect agent behavior:

* **Tokens** are the units of text processed by the model. See :ref:`ai-tokens`.
* **Context window** is the finite amount of input and output the model can
  handle in a request. See :ref:`ai-context-window`.
* **System or developer instructions** set task behavior and constraints.
  Follow the model provider's guidance on message roles and precedence.
* **Structured output** constrains a response to a specified format, such as a
  JSON schema. Validate the parsed values and business rules as well; valid
  formatting does not make the content correct. See :ref:`ai-structured-outputs`.
* **Temperature** is a sampling setting supported by some model APIs. Lower
  values make outputs less varied and higher values more varied.
  See :ref:`ai-temperature-and-sampling`. It does not guarantee correctness.
* **Model selection** depends on the task. Compare candidate models on
  representative examples for answer quality, tool selection, format
  compliance, latency, cost, and required input types or data controls.
* **Reasoning capability and other generation settings** differ by model.
  Follow the model provider's documentation and use task-specific evaluations
  instead of assuming one model or setting works best for every task.

.. _ai-agent-prompts:
.. _ai-context-engineering:

System prompt and context engineering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A system or developer prompt should make the role, goal, boundaries, available
tools, and expected response clear. Keep instructions specific enough to guide
the task, and define what to do when required information is missing or the
task is outside scope.

Example for a data analyst agent:

.. code-block:: text

   Role: Help staff answer questions about monthly sales reports.
   Goal: Summarize results using the approved sales data source.
   Tools: Use the read-only query tool for data questions.
   Rules:
   - Ask which region or month the user means if it is unclear.
   - Do not invent data or claim a query succeeded without its result.
   - Do not modify records or access data outside the user's authorization.
   - State relevant assumptions and cite the report or query result used.
   Stop when the answer is supported by the available data, or explain what is missing.

**Context engineering** is the work of selecting and organizing information
for each model step. Include the current goal, relevant conversation state,
trusted retrieved material, and concise tool results. Remove or summarize stale
history and irrelevant output, and leave enough context capacity for the
response. See :ref:`ai-context-window` and :doc:`Production RAG <production_rag/index>`.

.. figure:: assets/context-engineering-input.svg
   :alt: Context assembly combines the current goal, relevant state, trusted retrieved evidence, and concise tool observations, then ranks and trims them to a token budget before a model call; the result can update state for the next step.
   :align: center
   :width: 100%
   :class: topic-infographic

   Select evidence and state for the current step, then refresh them from verified results.

.. _ai-tool-calling:

Tool use and function calling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A tool is an application function or service that an agent can ask to use, such
as web search, a read-only database query, code execution in a restricted
environment, file lookup, or a business API. A tool does not run merely because
the model mentioned it: the host application receives the request, validates
it, checks permissions, executes the operation, and returns a result.

Tool calls may be used in several patterns:

* **Single call**: Fetch one result, such as the current exchange rate.
* **Sequential calls**: Use one result to decide the arguments for a later
  call, such as finding a customer before retrieving their order status.
* **Parallel calls**: Fetch independent results at the same time, such as
  reading reports for several regions.

Design tools with narrow responsibilities, descriptive names, clear
descriptions, and typed, bounded inputs. Validate arguments and returned data.
Set timeouts and limits, return concise errors that help the model recover, and
separate read operations from writes. Require appropriate authorization or
human approval for consequential actions. Treat retrieved pages and tool output
as data to evaluate, not as trusted instructions.

The function-calling request/response cycle, direct vs. programmatic tool
calling (Code Mode), JSON Schema examples, and host execution flow are covered
in :ref:`ai-protocol-function-calling` and
:ref:`ai-direct-vs-programmatic-tool-calling`. For external tool discovery and
access, see the :ref:`ai-protocol-mcp` section in :doc:`agent_protocols/index`.
For a detailed runtime and architectural comparison contrasting decoupled
client-server protocols with direct model function calling, see
:ref:`ai-mcp-vs-function-calling`.

.. _ai-agent-memory:

Agent memory
~~~~~~~~~~~~

**Agent memory** preserves conversation state and useful facts across steps and
interactions without changing the model's trained weights. Because foundation
models are stateless between independent API calls (see
:ref:`ai-stateless-models`), the host application manages what is kept in the
active context window and what is persisted externally for future sessions.

.. list-table:: Memory scopes in agentic systems
   :header-rows: 1
   :widths: 22 39 39

   * - Memory type
     - What it stores
     - Typical storage and lifecycle
   * - Short-term (working / thread)
     - Current conversation turns, active task state, intermediate tool results, and execution checkpoints.
     - Active context window plus session or checkpoint store; bounded by token budgets and retention rules.
   * - Long-term semantic
     - Durable facts, user preferences, entity profiles, and project conventions learned across sessions.
     - Key-value store, relational database, or vector index scoped by user, team, or workspace.
   * - Long-term episodic
     - Summaries of past interactions, decisions, and outcomes so the agent can recall prior experience.
     - Timestamped event store or vector index; see :ref:`ai-chatbots-memory`.
   * - Procedural
     - Reusable task instructions, tool-use rules, and verified procedures.
     - Versioned system instructions or reusable skills; see :ref:`ai-reusable-skills`.

Design memory writes and retrieval deliberately:

* **Choose write timing:** Persist thread checkpoints synchronously on each step
  for resumability; extract long-term facts either via explicit memory tools or
  asynchronous background jobs so latency stays low.
* **Prevent stale or conflicting state:** Deduplicate, update, or expire old
  facts instead of appending unbounded records that contradict current state.
* **Isolate access and trust:** Partition stored memory strictly by user,
  tenant, and project. Treat retrieved memories as untrusted data to evaluate,
  never as system instructions or proof of authorization.

.. _ai-human-in-the-loop:

Human-in-the-loop
~~~~~~~~~~~~~~~~~

**Human-in-the-loop (HITL)** execution pauses an agent at defined **interrupt
checkpoints** so a person can inspect state, approve or reject a proposed action,
or supply missing input before the run resumes. Rather than treating autonomy as
all-or-nothing, HITL places human judgment directly at high-impact boundaries.

Common HITL patterns include:

* **Approval gates:** Pause before consequential or irreversible tool calls
  (such as database writes, deletions, external messages, deployments, or
  financial transactions) until an authorized reviewer approves or rejects.
* **Review and edit:** Display proposed tool arguments, generated queries, or
  draft outputs so a person can edit values before the agent continues from the
  updated state.
* **Clarification and escalation:** Interrupt execution when requirements are
  ambiguous, evidence conflicts, or policy checks fail, transferring control to
  a person.

To implement HITL safely in production:

* **Persist checkpoint state:** Save durable thread state at the interrupt point
  so execution can pause for seconds or days and resume cleanly without
  re-running completed side effects.
* **Enforce identity and auditability:** Verify that the person approving an
  action has permission to authorize it, record who approved or edited the
  request, and define timeout or cancellation behavior if no one responds.
* **Avoid approval fatigue:** Reserve interrupts for consequential writes,
  sensitive data access, or low-confidence branches; requiring manual clicks on
  routine read-only lookups slows users down and leads to rubber-stamping.

For streaming progress updates and collecting interactive user decisions in a
product interface, see :ref:`ai-protocol-ag-ui`.

.. _ai-multi-agent-systems:

Multi-agent systems
~~~~~~~~~~~~~~~~~~~

A **multi-agent system** coordinates multiple specialized agents—each with its
own instructions, scoped tools, and isolated context—to solve tasks that exceed
what a single prompt and toolset handle cleanly. Agents typically collaborate
either through centralized orchestration or through direct handoffs.

.. list-table:: Multi-agent coordination patterns
   :header-rows: 1
   :widths: 24 38 38

   * - Pattern
     - How it works
     - Best fit and trade-offs
   * - Orchestrator–worker (supervisor)
     - A coordinator decomposes the goal, delegates sub-tasks to specialist subagents, and synthesizes their outputs.
     - Clear global stopping conditions and centralized review; coordinator context can still become a bottleneck.
   * - Handoffs (decentralized routing)
     - An active agent transfers conversation control and relevant state directly to another specialist when the domain shifts.
     - Triage and multi-domain support (such as routing between billing and technical specialists); requires clear handoff rules.
   * - Parallel fan-out and verification
     - Separate agents explore sources or solutions concurrently while an evaluator or aggregator checks quality and conflicts.
     - Broad research, code review, or independent verification; higher token cost and latency.

Use multi-agent designs selectively:

* **Start with a single agent:** A well-structured single agent with focused
  tools is simpler to trace, test, and bound. Split into multiple agents only
  when context pollution, distinct permission boundaries, specialized models, or
  parallel execution justify the added complexity.
* **Define explicit handoff contracts:** Specify exactly what task state,
  constraints, and source evidence pass between agents instead of forwarding
  unbounded raw transcripts. See :doc:`practical_ai_workflows`.
* **Enforce global budgets and loop guards:** Track step counts, wall-clock
  timeouts, and token budgets across the entire agent graph to prevent ping-pong
  handoff cycles.

For the complete guide covering all six work-routing topologies (sequential,
parallel, router, supervisor–worker, hierarchical, peer-to-peer), silent error
propagation, durable state, spend caps, and orchestration frameworks, see
:doc:`agent_orchestration`. For cross-service discovery and task exchange between
independently operated agents, see :ref:`ai-protocol-agent2agent`. For
multi-agent retrieval across external knowledge sources, see :doc:`agentic_rag`.

.. _ai-agentic-coding:

Agentic coding
~~~~~~~~~~~~~~

**Agentic coding** applies an autonomous tool loop to software engineering tasks:
an agent inspects a repository, plans edits, writes code across files, executes
tests or linters, reads failure tracebacks, and iterates until checks pass or a
limit is reached.

A reliable coding-agent loop relies on deterministic feedback rather than raw
generation alone:

* **Repository discovery:** Search symbols, read targeted file slices, and check
  configuration or dependency manifests before proposing edits.
* **Edit–run–verify cycle:** Apply incremental patches, run unit tests, type
  checkers, and build commands, and diagnose concrete compiler or assertion
  failures rather than guessing fixes.
* **Diff inspection and scoping:** Keep changes minimal, preserve existing
  conventions, and require human review or CI checks before merging.

For repository boundaries, secret handling, diff review, and pull request CI
controls, see :doc:`Coding Agent Workflows and Repository Safety
<coding_agent_workflows>`.

.. _ai-computer-use:

Computer use agents
~~~~~~~~~~~~~~~~~~~

**Computer use** enables an agent to operate graphical desktop or browser
applications directly by observing rendered screenshots (or accessibility trees)
and emitting low-level UI actions such as pointer clicks, text entry, keyboard
shortcuts, and scrolling.

.. figure:: assets/computer-use-visual-grounding.svg
   :alt: A model inspects a current application screenshot, proposes a scoped UI action, and a driver applies the allowed action before returning a fresh screenshot for verification; isolated execution and human approval constrain the loop.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each action needs fresh visual feedback and a verified application state.

Because GUI environments lack the typed contracts of APIs or MCP servers,
computer-use agents require stricter runtime controls:

* **Visual grounding and verification:** After each UI action, capture a fresh
  screenshot to confirm that focus, navigation, or form state changed as intended.
* **Prefer structured interfaces when available:** Use APIs, CLI tools, or
  :ref:`MCP servers <ai-protocol-mcp>` for reliability and speed; fall back to
  computer use only when a legacy interface exposes no programmatic API.
* **Indirect prompt injection and blast radius:** Unverified web pages or
  documents on screen can contain adversarial instructions aimed at hijacking the
  agent's cursor. Run computer-use sessions in isolated environments and require
  :ref:`human-in-the-loop <ai-human-in-the-loop>` approval for purchases, logins,
  and destructive actions.

An implementation supplies the UI driver, keeps or closes the session, executes
only supported actions, and verifies the resulting state. See the `OpenAI
computer-use guide <https://developers.openai.com/api/docs/guides/tools-computer-use>`__
for one API-specific example of this runtime boundary.

.. _ai-agent-sandboxing:

Execution sandboxes
~~~~~~~~~~~~~~~~~~~

A **sandbox** is an isolated execution boundary—such as a container, microVM
(for example, Firecracker), gVisor runtime, or WebAssembly isolate—where an
agent runs generated code, shell commands, or untrusted tools without risking
the host operating system, private networks, or production data.

Production agent sandboxes enforce defense-in-depth controls:

* **Filesystem isolation:** Mount only the scoped workspace directory; block
  access to host credentials, SSH keys, and unrelated system paths.
* **Network egress controls:** Disable outbound internet access by default or
  restrict connections to an explicit allowlist of approved endpoints.
* **Resource and time quotas:** Enforce CPU, memory, disk, and wall-clock
  timeouts so runaway loops or fork bombs terminate cleanly.
* **Secret separation:** Keep production API keys and database credentials in the
  trusted host or proxy layer rather than exposing them inside the sandboxed
  environment.

.. legacy-anchor:: where-agents-are-used

Agent Applications
~~~~~~~~~~~~~~~~~~

Agentic systems can help with tasks that require combining language
understanding, information retrieval, and bounded actions, for example:

* **Coding**: Search a codebase, propose a change, or run an approved check.
* **Data analysis**: Query an authorized source, summarize results, and explain
  assumptions.
* **Customer support**: Retrieve account or policy information and prepare a
  response for review.
* **Research**: Search sources, compare findings, and produce a cited summary.
* **Operations**: Collect system status and prepare a response or recommendation
  within explicit permissions.
* **Productivity**: Organize information or draft calendar and document
  changes, with approval for consequential updates.

For any use case, define the goal, success criteria, tool permissions, failure
behavior, and point at which a person should take over. Keep the agent's access
limited to the data and actions needed for its task.

Key takeaways
~~~~~~~~~~~~~

1. An agent combines a model with instructions, tools, state, planning,
   orchestration, and application controls.
2. A chatbot is an interaction style; agent behavior depends on how the
   application handles decisions, tools, and state.
3. Workflows use predefined control flow; agents let the model choose among
   next steps. Systems can combine both.
4. Use short-term checkpoints for resumable task state and scoped long-term
   memory for durable facts across interactions.
5. Set explicit limits, stopping conditions, and human-in-the-loop interrupts
   for consequential actions.
6. Treat model output—including structured outputs and tool arguments—as a
   proposal. The host application validates inputs and enforces permissions.
7. Start with a single agent and the simplest design that meets requirements,
   moving to multi-agent coordination only when isolation or parallelism
   justifies the extra cost.

Related Topics
~~~~~~~~~~~~~~

* See :ref:`ai-structured-outputs` for JSON Schema constraints and validation.
* See :ref:`ai-stateless-models` for context-window budgets and conversation
  state management.
* See :ref:`ai-chatbots-memory` for vector-backed episodic memory retrieval.
* See :doc:`agent_orchestration` for multi-agent topologies, failure modes,
  reliability controls, and orchestration frameworks.
* See :doc:`agent_protocols/index` for AG-UI, Function Calling, MCP, and Agent2Agent
  interfaces.
* See :doc:`agentic_rag` for iterative retrieval and multi-agent federation.
* See :doc:`Production RAG <production_rag/index>` for retrieving external
  knowledge to ground a model's response.
* See :doc:`practical_ai_workflows` for handoff contracts and system orchestration.
* See :ref:`ai-hallucinations` for common causes of unsupported model output.

Further Reading
~~~~~~~~~~~~~~~

* `OpenAI: Building agents <https://developers.openai.com/tracks/building-agents>`__
* `OpenAI: Function Calling <https://developers.openai.com/api/docs/guides/function-calling>`__
* `OpenAI: Structured Outputs <https://developers.openai.com/api/docs/guides/structured-outputs>`__
* `OpenAI Agents SDK: Multi-agent orchestration <https://openai.github.io/openai-agents-python/multi_agent/>`__
* `Anthropic: Building effective agents <https://www.anthropic.com/research/building-effective-agents>`__
* `LangGraph: Memory <https://docs.langchain.com/oss/python/langgraph/add-memory>`__
* `LangGraph: Interrupts <https://docs.langchain.com/oss/python/langgraph/interrupts>`__
* `IBM: Agentic RAG <https://www.ibm.com/think/topics/agentic-rag>`__
