.. _ai-framework-selection:

Selecting Frameworks for RAG and Agent Workflows
================================================

RAG and agent frameworks overlap, but they package different parts of an AI
application. Some focus on document ingestion and retrieval, some provide
workflow control, and others help optimize model programs against evaluation
data. Choose based on the capability your application needs and the amount of
runtime behavior your team wants a library to own.

For the underlying patterns, see :doc:`Production RAG <production_rag/index>`,
:doc:`AI Agents <agents>`, and :doc:`Agent Orchestration <agent_orchestration>`.
This guide compares the framework roles and trade-offs; it does not rank model
quality or replace evaluation on your own workload.

.. figure:: assets/ai-framework-capability-landscape.svg
   :alt: Frameworks grouped by their primary engineering role: retrieval and data composition, model-program optimization, agent and workflow control, and the current Microsoft framework lineage. The groups overlap and are not a ranking.
   :align: center
   :width: 100%
   :class: topic-infographic

   Frameworks occupy different layers of an AI system; identify the layer you
   need before comparing libraries within it.

Framework Roles and Scope
-------------------------

These projects are not interchangeable implementations of the same abstraction.
Some are designed to help assemble a retrieval system; others manage a
multi-step agent runtime. **DSPy** is primarily a programming and optimization
approach for model pipelines, while **Pydantic AI** emphasizes typed Python
boundaries. A framework can cover more than one role, and project capabilities
change over time.

The map is an orientation aid, not a ranking. Confirm the current API, license,
release activity, supported runtimes, and deployment model before adopting a
dependency.

Choosing by Workload
--------------------

Start with the part of the system that is difficult to implement or maintain.
The following path narrows the search to a few candidates; validate the choice
with a small, representative prototype.

.. figure:: assets/ai-framework-selection-path.svg
   :alt: A workload selection path routes document-heavy retrieval to LlamaIndex or Haystack, broad model and data integrations to LangChain, explicit stateful control to LangGraph or Microsoft Agent Framework, typed Python agent boundaries to Pydantic AI, measurable prompt optimization to DSPy, role-based teams to CrewAI, minimal code-agent experiments to smolagents, and simple workloads to a direct SDK and plain code. Existing AutoGen or Semantic Kernel systems are directed to migration planning.
   :align: center
   :width: 100%
   :class: topic-infographic

   Narrow the options by the capability the workload needs, then compare them
   against the same data, evaluation set, and operational limits.

Framework Comparison
--------------------

The table captures each project's current center of gravity. A listed strength
is a reason to evaluate a project, not a guarantee that it will outperform
another option on a particular corpus, task, or team.

.. list-table:: Frameworks by Engineering Fit
   :header-rows: 1
   :widths: 17 31 29 23

   * - Project
     - Primary fit
     - Evaluate it when
     - Check carefully
   * - `LangChain <https://docs.langchain.com/oss/python/langchain/overview>`__
     - Model and tool integrations, reusable components, and a higher-level starting point for LLM applications.
     - You need to connect an existing provider, retriever, or tool and want a broad set of composable integrations.
     - Inspect the actual prompt, message history, and generated request; move complex control flow to a more explicit runtime when needed.
   * - `LangGraph <https://docs.langchain.com/oss/python/langgraph/overview>`__
     - Graph-based orchestration for stateful, long-running workflows and agents.
     - You need explicit branches, loops, checkpoints, resumability, or human review in the execution path.
     - Define state and persistence deliberately; graph structure does not make external side effects idempotent.
   * - `LlamaIndex <https://docs.llamaindex.ai/en/stable/getting_started/concepts.html>`__
     - Data ingestion, indexing, retrieval, query engines, and workflows that use data sources as tools.
     - Document access and retrieval quality are central to the product, especially across varied sources or retrieval patterns.
     - Measure ingestion correctness, permissions, retrieval relevance, citation quality, and freshness with your own corpus.
   * - `Haystack <https://docs.haystack.deepset.ai/docs/concepts-overview>`__
     - Explicit components and pipelines for retrieval and generation, with agents available as components.
     - You want inspectable pipeline connections, reusable components, and clear separation between fixed pipelines and agent-selected tool calls.
     - Validate integrations and the amount of custom component code the production system will own.
   * - `DSPy <https://dspy.ai/>`__
     - Declarative model programs and optimization against a metric and evaluation data.
     - You have a repeatable task, a useful evaluation set, and a measurable target for improving prompts or model programs.
     - Optimizers can overfit an incomplete metric or dataset; retain held-out evaluations and inspect the compiled program.
   * - `CrewAI <https://docs.crewai.com/en/introduction>`__
     - Role-based agent crews paired with flows for stateful, event-driven control.
     - A task can be described as a small team of specialists, and you want a higher-level crew abstraction inside a more controlled flow.
     - Bound delegation, iterations, tool permissions, spend, and final approval in code and runtime policy.
   * - `Pydantic AI <https://pydantic.dev/docs/ai/>`__
     - Typed Python agents, dependency injection, tool definitions, and validated outputs.
     - Your application is Python-first and benefits from explicit input, output, and dependency contracts.
     - Confirm that the provider, integrations, and runtime features you need are supported at the versions you plan to deploy.
   * - `smolagents <https://huggingface.co/docs/smolagents/en/index>`__
     - A small Python agent library with code-writing and tool-calling agent styles.
     - You want a compact implementation that is easy to inspect for a learning exercise or a narrowly scoped internal tool.
     - Treat generated code execution as untrusted: provide an isolated sandbox, resource limits, and scoped credentials.
   * - `Microsoft Agent Framework <https://learn.microsoft.com/en-us/agent-framework/overview>`__
     - Microsoft's current multi-language SDK for agents and graph-based workflows.
     - Your stack uses Microsoft technologies or you need its .NET/Python workflow and interoperability support.
     - Compare provider support, hosting requirements, workflow persistence, and the current migration path for existing Microsoft projects.
   * - `AutoGen <https://github.com/microsoft/autogen>`__
     - Historical multi-agent patterns and existing AutoGen applications.
     - You are maintaining an existing system or studying the design that informed its successor.
     - The Microsoft repository was archived on 20 November 2026 and is read-only; it no longer receives Microsoft maintenance or security fixes. Plan migration rather than selecting it for new production work.
   * - `Semantic Kernel <https://github.com/microsoft/semantic-kernel>`__
     - Existing applications built around Semantic Kernel's model and plugin abstractions.
     - You are supporting a deployed Semantic Kernel system or planning a migration within the Microsoft ecosystem.
     - Microsoft identifies Agent Framework as its successor for agent development. Check current support and migration guidance before extending a new system on the older API.

Microsoft's current documentation describes Agent Framework as the successor
to Semantic Kernel and AutoGen. Microsoft published migration guidance for both
projects; AutoGen's repository is now archived. For new Microsoft agent work,
evaluate `Microsoft Agent Framework <https://learn.microsoft.com/en-us/agent-framework/overview>`__
and review the official `Semantic Kernel migration guide <https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/>`__
and `AutoGen migration guide <https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/>`__.
Project status was checked on 29 November 2026; confirm current release and
support details before adopting or upgrading a framework.

Retrieval Frameworks and RAG Quality
------------------------------------

For document-heavy products, start with the retrieval system you need to
operate. LlamaIndex and Haystack foreground data and retrieval abstractions;
LangChain provides broader application components and integrations. These
overlap, and none removes the need to design and measure the retrieval path.

RAG quality depends on source extraction, chunk boundaries, indexing,
permissions, retrieval and reranking, prompt construction, and answer
evaluation. A framework will not repair a poor corpus or a weak retrieval
strategy by itself. Use the relevant guides for
:doc:`data cleaning <production_rag/data_cleaning>`,
:doc:`chunking <production_rag/chunking_strategies>`,
:doc:`retrieval and generation <production_rag/retrieval_and_generation>`, and
:doc:`RAG evaluation <production_rag/operations>`.

DSPy is a different choice: it helps express and optimize model programs
against an explicit metric. It can complement a retrieval framework, but it
requires evaluation examples that reflect the behavior the application should
produce.

Agent Frameworks and Control Flow
---------------------------------

When an agent must branch, retry, wait for a person, or resume after a process
restart, compare how each candidate models state and execution. LangGraph and
Microsoft Agent Framework expose workflow-oriented control. CrewAI pairs
role-based crews with flow control. Pydantic AI is a typed Python agent
framework, while smolagents keeps the core agent loop compact and supports
Python code actions as well as structured tool calls.

Choose a framework only when its abstraction reduces real application work.
For a bounded agent loop, a provider SDK and ordinary Python can be easier to
inspect and maintain. The agent architecture guide covers
:doc:`tool loops, memory, reusable skills, and human approval <agents>`; the
:doc:`orchestration guide <agent_orchestration>` covers routing topologies,
state, retries, and production coordination controls.

Framework Evaluation Criteria
-----------------------------

Every candidate can produce a working demo. Evaluate the behavior that becomes
operationally important after the prototype:

* **Request visibility:** Can an engineer inspect the fully rendered prompt,
  model parameters, tool schemas, and payload for a failed run?
* **State and recovery:** Is state explicit? What is checkpointed, how is a run
  resumed, and what happens if a side effect succeeds before the process fails?
* **Control limits:** Can code enforce timeouts, retry budgets, maximum steps,
  token limits, and per-run cost ceilings?
* **Human approval:** Can sensitive tool actions pause for review and resume
  without losing the execution state?
* **Data and tool access:** Are permissions enforced outside the prompt, with
  scoped credentials and auditable access to retrieved data?
* **Evaluation and tracing:** Can you inspect tool choices and intermediate
  steps, and run regression evaluations against your task data?
* **Ownership and exit cost:** Which prompts, business rules, state schemas,
  and tool definitions become framework-specific? Can they remain in your own
  modules behind ordinary interfaces?
* **Maintenance:** Is the project active, does the license fit, and can the
  team support its runtime and dependency upgrades?

Framework features reduce implementation effort only when they match the
failure modes you need to handle. For example, a graph checkpointer can preserve
workflow state, but a payment or email tool still needs idempotency and a
clearly defined retry policy.

Keeping the Exit Path Understandable
------------------------------------

Keep business rules, prompts, tools, and evaluation cases in application-owned
modules. Persist business records in the application's data store. Treat
framework-specific state as runtime state unless its serialization and
compatibility guarantees are part of the system design.

.. figure:: assets/ai-framework-ownership-boundaries.svg
   :alt: An AI application stack separates application-owned goals, business rules, prompts, tools, evaluations, and durable business data from the framework's replaceable orchestration state and provider SDK requests. Operational controls span each layer.
   :align: center
   :width: 100%
   :class: topic-infographic

   Keep the parts that define the product under application ownership; adopt a
   framework for the execution capability it provides.

This boundary keeps a migration focused. Replacing an orchestration library
can still require real work, especially when business logic depends on its
state model, decorators, or tracing format. The goal is to make that cost
visible and bounded, rather than to assume a framework switch will be free.

Practical Adoption Sequence
---------------------------

1. **Start with a provider SDK and the smallest working flow.** Confirm the
   input and output contract, latency, model behavior, and business value.
2. **Build a representative evaluation set.** Measure retrieval and answer
   quality for RAG, or task completion, tool selection, and safety behavior for
   an agent. See :doc:`AI Evaluation and Observability <evaluation_and_observability>`.
3. **Name the limitation that justifies a framework.** Examples include
   multiple retrieval sources, inspectable graph branches, durable checkpoints,
   or typed model outputs.
4. **Prototype the candidate on the same workload.** Compare behavior, prompt
   visibility, failure recovery, latency, cost, and developer effort.
5. **Keep execution bounded in production.** Add step and spend limits,
   timeouts, tracing, least-privilege tools, safe retries, and human approval
   where an action has significant consequences.
6. **Review the dependency as the project changes.** Pin a known-good release,
   track breaking changes, and keep a migration path for framework-specific
   state and APIs.

Related Topics
--------------

* :doc:`Production RAG <production_rag/index>` — ingestion, chunking, retrieval,
  generation, operations, and evaluation.
* :doc:`AI Agents <agents>` — agent loops, tool use, memory, and safety controls.
* :doc:`LangGraph Guide <langgraph/index>` — explicit graph state, routing,
  checkpointing, composition, and recovery mechanics.
* :doc:`Agent Orchestration <agent_orchestration>` — multi-agent workflows,
  topologies, checkpoints, and production reliability.
* :doc:`AI Evaluation and Observability <evaluation_and_observability>` —
  quality measurement, tracing, and release monitoring.
* :doc:`Agent Protocols <agent_protocols/index>` — MCP, A2A, function calling,
  and permission boundaries.
