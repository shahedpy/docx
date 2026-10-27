.. _ai-agent-protocols:

================================
AI Agent Communication Protocols
================================

Modern autonomous AI systems do not operate as isolated prompt-and-response
chatbots. Production agents coordinate with user interfaces, invoke external
tools, interface directly with foundation models, and collaborate with specialized
peer agents.

To prevent brittle, proprietary integrations and maintain security boundaries,
four core communication protocols have emerged to standardize these operational
interfaces:

1. **Agent-User Interaction Protocol (AG-UI)**: Standardizes real-time,
   event-driven communication between AI agents and user-facing applications.
2. **OpenAI Function Calling Protocol**: Standardizes how foundation models
   declare tools, parse execution intents, and preserve multi-turn state.
3. **Model Context Protocol (MCP)**: Standardizes how AI agents discover and
   access external resources, databases, execution environments, and tools.
4. **Agent2Agent (A2A) Protocol**: Standardizes how autonomous AI agents
   discover peer capabilities, delegate subtasks, and share artifacts.

.. figure:: assets/ai-agent-protocols-overview.svg
   :alt: High-level architectural map showing the four distinct communication boundaries of autonomous AI systems: AG-UI connects user applications, Function Calling connects model cores, MCP connects external resources, and Agent2Agent connects peer agents.
   :align: center
   :width: 100%
   :class: topic-infographic

   The four standardized communication boundaries of modern autonomous agent systems.

Protocol Comparison Matrix
--------------------------

Each protocol operates at a distinct architectural boundary within the agent
stack:

.. list-table::
   :widths: 20 25 25 30
   :header-rows: 1

   * - Protocol
     - Communication Boundary
     - Primary Transport / Format
     - Core Responsibility
   * - **AG-UI**
     - User Application ↔ Agent Host
     - Server-Sent Events (SSE), WebSockets, JSON
     - Streaming tokens, thought progression, Human-in-the-Loop (HITL) approval gates, and generative UI state.
   * - **Function Calling**
     - Agent Host ↔ Foundation Model (LLM)
     - Model Provider HTTP APIs, JSON Schema
     - Declaring callable signatures, validating structured arguments, and preserving multi-turn conversational state.
   * - **MCP**
     - Agent Host / Client ↔ External Tool Servers
     - JSON-RPC 2.0 over ``stdio`` (local) or SSE (remote)
     - Exposing discoverable resources, executing tools, providing prompt templates, and managing sandboxed side-effects.
   * - **Agent2Agent (A2A)**
     - Primary Agent ↔ Specialized Peer Subagents
     - Async Message Bus, gRPC, HTTP REST, JSON/Protobuf
     - Publishing agent manifests, negotiating subtasks, delegating execution, and peer review verification.

.. _ai-protocol-mcp:

Model Context Protocol (MCP)
----------------------------

The **Model Context Protocol (MCP)** is an open standard developed to solve the
M×N integration problem in AI applications. Without a common protocol, every
agent framework requires bespoke integration code for every database, issue
tracker, filesystem, and API. MCP establishes a universal, vendor-agnostic
client-server interface.

.. figure:: assets/mcp-architecture-and-flow.svg
   :alt: Detailed architecture diagram of the Model Context Protocol (MCP): An MCP Client embedded in the host communicates over stdio or SSE with an external MCP Server exposing resources, executable tools, and prompt templates using JSON-RPC 2.0.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol (MCP) host-client-server architecture and JSON-RPC 2.0 flow.

Architecture Components
~~~~~~~~~~~~~~~~~~~~~~~

MCP separates responsibilities into three distinct roles:

- **MCP Host**: The coordinating application environment (such as an IDE,
  chat workstation, or autonomous runtime) that manages client lifecycles and
  enforces security policies.
- **MCP Client**: A protocol participant embedded within the host that
  maintains a 1:1 connection with an MCP server, negotiating protocol versions
  and translating agent requests.
- **MCP Server**: A focused, lightweight executable or service that exposes
  specific capabilities (such as local filesystem access, PostgreSQL queries,
  or GitHub pull request management).

MCP Primitives
~~~~~~~~~~~~~~

MCP defines four standard primitives:

1. **Resources**: Read-only, file-like data representing context (e.g., source
   code files, database schemas, documentation pages, system logs).
2. **Tools**: Executable functions that can perform computations, modify state,
   or fetch external data. Tools require explicit parameter definitions and can
   trigger human approval gates.
3. **Prompts**: Pre-packaged, reusable prompt templates designed by server
   authors to guide models through server-specific tasks.
4. **Sampling**: An advanced primitive allowing an MCP server to request model
   inference through the host, keeping API keys securely centralized in the host.

Transport and Message Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP relies on **JSON-RPC 2.0**. Messages are exchanged over two standard
transports:

- ``stdio``: Standard input and output streams. Ideal for local tools, CLI
  utilities, and desktop environments due to low latency, simple process
  isolation, and zero network configuration.
- ``SSE`` (Server-Sent Events) over HTTP: Designed for distributed services,
  remote enterprise microservices, and multi-tenant cloud tools.

Example Tool Invocation Request (JSON-RPC 2.0):

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "req-101",
     "method": "tools/call",
     "params": {
       "name": "query_database",
       "arguments": {
         "query": "SELECT user_id, email, status FROM users WHERE status = 'suspended' LIMIT 5;"
       }
     }
   }

Example Server Response:

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "req-101",
     "result": {
       "content": [
         {
           "type": "text",
           "text": "[{\"user_id\": 412, \"email\": \"user412@example.com\", \"status\": \"suspended\"}]"
         }
       ],
       "isError": false
     }
   }

.. _ai-protocol-ag-ui:

Agent-User Interaction Protocol (AG-UI)
---------------------------------------

The **Agent-User Interaction Protocol (AG-UI)** addresses the user experience and
front-end integration challenges unique to autonomous agents. Unlike simple
request-response APIs, autonomous agents may run for minutes, perform background
research, hit intermediate roadblocks, and require human verification before
executing sensitive operations.

.. figure:: assets/ag-ui-interaction-and-hitl.svg
   :alt: Interactive workflow diagram of the Agent-User Interaction Protocol (AG-UI): Demonstrating bidirectional real-time event streaming over SSE, token streaming, thought progression, Human-in-the-Loop (HITL) approval gates, and client state synchronization.
   :align: center
   :width: 100%
   :class: topic-infographic

   Agent-User Interaction Protocol (AG-UI) real-time streaming and Human-in-the-Loop (HITL) approval flow.

Core Responsibilities
~~~~~~~~~~~~~~~~~~~~~

- **Real-Time Event Streaming**: Emitting continuous status updates, reasoning
  steps (chain-of-thought visibility), and token-by-token output over persistent
  connections.
- **Human-in-the-Loop (HITL) Interruption**: Standardizing how an agent pauses
  execution to request user confirmation, file diff review, or credential input,
  and how the client delivers user decisions.
- **Generative UI State Synchronization**: Streaming structured UI components
  (such as interactive forms, charts, tables, and conflict resolution diffs)
  directly into the front-end application.
- **Session Control & Steering**: Allowing users to pause, steer, cancel, or
  inject guidance into an active agent trajectory without losing existing state.

Event Lifecycle Example
~~~~~~~~~~~~~~~~~~~~~~~

An AG-UI stream utilizes typed Server-Sent Events (SSE):

.. code-block:: http

   HTTP/1.1 200 OK
   Content-Type: text/event-stream
   Cache-Control: no-cache
   Connection: keep-alive

   event: agent_status
   data: {"session_id": "sess-89", "state": "thinking", "step": 3, "summary": "Searching documentation index"}

   event: thought_delta
   data: {"content": "Found 3 matching references. Evaluating deployment constraints..."}

   event: hitl_action_request
   data: {"action_id": "act-554", "tool": "terminal_exec", "risk_level": "high", "command": "DROP TABLE temp_migration_01;", "prompt": "Confirm dropping temporary migration table?"}

   event: agent_status
   data: {"session_id": "sess-89", "state": "awaiting_user_approval", "action_id": "act-554"}

The client UI renders an interactive modal. When the user clicks **Approve**,
the client posts an action response back to the agent:

.. code-block:: json

   {
     "session_id": "sess-89",
     "action_id": "act-554",
     "decision": "approved",
     "feedback": null
   }

.. _ai-protocol-function-calling:

OpenAI Function Calling Protocol
--------------------------------

The **OpenAI Function Calling Protocol** (and its counterparts in modern
foundation models) standardizes how models declare and select structured tools,
bridge natural language into deterministic function calls, and maintain
conversational context across multi-step execution loops.

.. figure:: assets/function-calling-execution-loop.svg
   :alt: Visual workflow of the Function Calling protocol: Step 1 defines JSON Schema tool signatures; Step 2 the LLM analyzes context and returns structured tool_calls; Step 3 the host executes the function in a sandbox; and Step 4 appends the tool role result back into conversation state to synthesize the final answer.
   :align: center
   :width: 100%
   :class: topic-infographic

   OpenAI Function Calling multi-turn execution loop and state preservation.

Contract and Execution Loop
~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Tool Schema Definition**: The host application supplies a list of available
   tools formatted as standard JSON Schemas inside the API request payload.
2. **Model Evaluation & Decision**: The model evaluates the conversational
   history alongside the tool schemas. If the model determines external data or
   action is required, it outputs a ``tool_calls`` structure containing a unique
   call ID, tool name, and JSON-encoded arguments.
3. **Host Dispatch**: The host runtime intercepts the ``tool_calls`` response,
   validates the arguments against the schema, and executes the underlying local
   or remote code.
4. **State Preservation & Follow-Up**: The host appends both the model's tool
   call request and the host's execution result (with ``role: "tool"``) back into
   the message array. The model is invoked again, now grounded with the execution
   result.

Python Implementation Example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   import json
   from openai import OpenAI

   client = OpenAI()

   # Step 1: Define the function contract with JSON Schema
   tools = [
       {
           "type": "function",
           "function": {
               "name": "get_system_metrics",
               "description": "Fetch real-time CPU, RAM, and disk utilization for a host.",
               "parameters": {
                   "type": "object",
                   "properties": {
                       "hostname": {
                           "type": "string",
                           "description": "Target server hostname or IP address.",
                       },
                       "metric_types": {
                           "type": "array",
                           "items": {"type": "string", "enum": ["cpu", "memory", "disk"]},
                           "description": "Specific metrics to retrieve.",
                       },
                   },
                   "required": ["hostname", "metric_types"],
               },
           },
       }
   ]

   messages = [
       {"role": "user", "content": "Check memory and CPU utilization on prod-api-01."}
   ]

   # Step 2: Request completion with tools enabled
   response = client.chat.completions.create(
       model="gpt-4o",
       messages=messages,
       tools=tools,
       tool_choice="auto",
   )

   response_message = response.choices[0].message
   tool_calls = response_message.tool_calls

   # Step 3: Dispatch function execution if requested
   if tool_calls:
       messages.append(response_message)  # Preserve assistant intent in state

       for call in tool_calls:
           fn_name = call.function.name
           fn_args = json.loads(call.function.arguments)

           # Simulate tool execution
           tool_output = json.dumps({"cpu_percent": 42.5, "memory_used_gb": 14.2, "memory_total_gb": 32.0})

           # Step 4: Return execution output with role 'tool'
           messages.append({
               "role": "tool",
               "tool_call_id": call.id,
               "content": tool_output,
           })

       # Step 5: Final completion synthesizing the tool result
       final_response = client.chat.completions.create(
           model="gpt-4o",
           messages=messages,
       )
       print(final_response.choices[0].message.content)

.. _ai-protocol-agent2agent:

Agent2Agent (A2A) Protocol
--------------------------

As software and business workflows grow in complexity, monolithic single-agent
architectures struggle with context window limits, conflicting system prompts,
and specialized tool proliferation. The **Agent2Agent (A2A) Protocol** governs
how autonomous agents discover, communicate, negotiate, and delegate tasks
across multi-agent networks.

.. figure:: assets/agent2agent-collaboration-flow.svg
   :alt: Multi-agent collaboration diagram of the Agent2Agent (A2A) Protocol: A primary orchestrator agent discovers peer capabilities via manifests, delegates structured subtasks, receives immutable artifacts, and conducts peer reviews across specialized subagents.
   :align: center
   :width: 100%
   :class: topic-infographic

   Agent2Agent (A2A) protocol capability discovery, task delegation, and artifact exchange.

Multi-Agent Topologies
~~~~~~~~~~~~~~~~~~~~~~

- **Hierarchical (Supervisor & Workers)**: A primary orchestrator breaks a large
  goal into subtasks, delegates them to specialized workers (e.g., Researcher,
  Coder, Tester), and synthesizes their deliverables.
- **Peer-to-Peer Collaborative Mesh**: Agents pass tasks and context laterally.
  For example, a Coding Agent completes a module and directly hands off an
  execution artifact to a QA Agent for validation.
- **Competitive or Consensus Groups**: Multiple agents independently propose
  solutions, followed by an Evaluator or voting agent selecting or synthesizing
  the best outcome.

Core Protocol Capabilities
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Capability Discovery & Agent Manifests**: Agents publish structured
   manifests declaring their supported skills, input schemas, latency profiles,
   and cost constraints.
2. **Task Delegation & Negotiation**: Standardized payloads for proposing
   tasks (``delegate_task``), accepting or rejecting with reasons
   (``accept_task``, ``reject_task``), and reporting milestones
   (``task_progress``).
3. **Artifact Handoff & Memory Isolation**: Rather than forwarding entire raw
   conversation histories (which quickly exhausts context windows), A2A passes
   immutable artifact references, summaries, and scratchpad states.
4. **Consensus & Peer Verification**: Structured review protocols where peer
   agents critique outputs, verify unit test coverage, and sign off before final
   submission.

A2A Message Payload Example
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: json

   {
     "protocol_version": "a2a/1.0",
     "message_id": "msg-8871",
     "sender": "agent://orchestrator-main",
     "recipient": "agent://security-auditor",
     "intent": "delegate_task",
     "payload": {
       "task_id": "subtask-14",
       "goal": "Audit pull request diff for SQL injection vulnerabilities and secret leakage.",
       "context_bundle": {
         "repository": "shahedpy/docx",
         "target_branch": "feature/agent-protocols",
         "diff_artifact_uri": "s3://artifacts/runs/run-992/diff.patch"
       },
       "deadline_ms": 30000,
       "required_verdict": ["APPROVED", "CHANGES_REQUESTED", "SECURITY_ALERT"]
     }
   }

End-to-End Architectural Synthesis
----------------------------------

In an enterprise autonomous engineering assistant, all four protocols function in
harmony:

1. **AG-UI**: A developer types in a web dashboard: *"Deploy database migrations
   and verify API performance on staging."* The request is streamed to the
   **Agent Host** via AG-UI events.
2. **Function Calling**: The Agent Host queries the foundation model with tool
   schemas. The model outputs a ``tool_calls`` payload requesting migration
   analysis.
3. **MCP**: The Agent Host translates the function call into an MCP
   ``tools/call`` request directed to a local PostgreSQL MCP server, obtaining the
   pending schema migrations.
4. **AG-UI (HITL)**: Because the migration modifies production-like tables, the
   Agent Host triggers an AG-UI ``hitl_action_request`` event. The developer
   reviews the SQL diff in the dashboard and clicks **Approve**.
5. **Agent2Agent (A2A)**: Upon migration completion, the primary agent uses A2A
   to dispatch a load-testing subtask to a specialized **Performance Benchmarking
   Agent**, passing the staging endpoint. The QA agent executes the benchmark,
   verifies latencies, and returns a signed audit artifact.
6. **AG-UI**: The primary agent streams the final verification report and summary
   card back to the developer's dashboard.

Troubleshooting and Best Practices
----------------------------------

- **Context Window Budgeting**: Avoid serializing large tool responses or deep
  multi-agent conversation histories into the prompt. Store large payloads in
  external storage and pass lightweight artifact references.
- **Schema Drift**: Ensure JSON Schema parameter descriptions are explicit,
  unambiguous, and include type constraints. Ambiguous descriptions lead to model
  hallucinations in argument generation.
- **Human Approval Timeouts**: In AG-UI, always implement timeouts and state
  persistence for pending approvals. If a user closes their browser, the agent
  must safely pause or park the trajectory rather than hanging worker processes.
- **Sandbox Tool Execution**: Treat all MCP server processes as untrusted.
  Enforce sandboxing, read-only permissions by default, and strict network
  isolation.
- **Multi-Agent Deadlock Prevention**: In A2A architectures, assign unique task
  IDs, enforce maximum recursion/delegation depths, and implement heartbeat
  checks to detect stuck or unresponsive subagents.

Related Topics
--------------

- :doc:`ai_engineering_concepts`: Core language model mechanics, context
  windows, tokens, and RAG architectures.
- :doc:`vector_database`: Vector embeddings and semantic document search.
- :doc:`ollama`: Local model hosting and development workflows.
- :doc:`../backend/api`: API fundamentals, REST patterns, and contract
  validation.
- :doc:`../system_analysis_and_design/architecture_patterns`: Service
  boundaries, distributed architectures, and decoupling strategies.
