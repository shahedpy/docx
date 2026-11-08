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
     - JSON-RPC 2.0 over ``stdio`` (local) or Streamable HTTP / SSE (remote)
     - Exposing discoverable resources, executing tools, providing prompt templates, and managing sandboxed side-effects.
   * - **Agent2Agent (A2A)**
     - Primary Agent ↔ Specialized Peer Subagents
     - Async Message Bus, gRPC, HTTP REST, JSON/Protobuf
     - Publishing agent manifests, negotiating subtasks, delegating execution, and peer review verification.

.. _ai-protocol-mcp:

Model Context Protocol (MCP)
----------------------------

The **Model Context Protocol (MCP)** is an open, vendor-agnostic standard developed
to solve the :math:`M \times N` integration problem in AI applications. Without a
universal protocol, every agent framework or host application must build bespoke,
proprietary connectors for every database, issue tracker, filesystem, and third-party
API. MCP replaces this fragmented ecosystem with a single open standard that allows
any foundation model, agent client, and external service to communicate
seamlessly.

.. figure:: assets/mcp-architecture-and-flow.svg
   :alt: Detailed architecture diagram of the Model Context Protocol (MCP): An MCP Host coordinates embedded MCP Clients, each communicating over stdio or Streamable HTTP with an external MCP Server exposing Tools, Resources, and Prompts using JSON-RPC 2.0.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol (MCP) host-client-server architecture, server primitives, and JSON-RPC 2.0 request flow.

Core Architecture and Coordination Roles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP establishes three distinct operational roles with explicit separation of
concerns:

- **MCP Host**: The coordinating application environment (such as an IDE,
  command-line agent, chat interface, or autonomous workflow runner). The host
  orchestrates client lifecycles, aggregates capabilities across multiple servers,
  injects retrieved context into the model's prompt window, and enforces security
  and user consent policies.
- **MCP Client**: A protocol participant embedded within the host application.
  MCP enforces a strict **1:1 client-to-server connection model**: each client
  maintains an isolated, stateful connection to exactly one MCP server over a
  defined transport, handling protocol negotiation, request framing, and event
  dispatching.
- **MCP Server**: A specialized, lightweight program or microservice that exposes
  specific capabilities to models. A server can be a local command-line executable
  accessing local files or a remote service providing enterprise database queries,
  Git operations, or CRM lookups.

Server Primitives and Control Hierarchy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP categorizes all server-provided capabilities into three foundational
primitives. Each primitive is governed by a distinct **control authority**,
dictating whether the model, the host application, or the human user decides when
it is invoked:

1. **Tools (Model-Controlled)**:
   Executable functions that an AI model can autonomously invoke to perform
   actions, modify system state, or query external tools. Tools are exposed with
   typed JSON Schema parameter definitions. The foundation model inspects these
   definitions and decides dynamically when and how to call them. Because tools can
   produce irreversible side effects (such as updating databases or writing files),
   they are subject to host-managed security and approval gates.
2. **Resources (Application-Controlled)**:
   Read-only context data exposed by the server and addressed by standard URIs
   (such as ``file:///workspace/src/app.py``, ``db:///users/schema``, or
   ``https://internal.api/docs``). Resources are application-controlled: the host
   application decides which resources to retrieve and attach to the model's
   context window (for example, when a user opens a file in an IDE). Servers can
   also publish dynamic resource templates, allow clients to subscribe to changes
   via ``resources/subscribe``, and emit live change notifications via
   ``notifications/resources/updated``.
3. **Prompts (User-Controlled)**:
   Reusable, parameterized prompt templates authored by server developers to
   standardize common workflows (for example, a ``/review-pr`` prompt requiring
   ``{{title}}`` and ``{{description}}``). Prompts are user-controlled: they are
   surfaced in the host UI as slash commands, menu options, or interactive actions.
   They are explicitly triggered by human operators and are never invoked
   automatically by the model.

.. list-table::
   :widths: 20 20 30 30
   :header-rows: 1

   * - Primitive
     - Control Authority
     - Addressing & Trigger
     - Primary Purpose
   * - **Tools**
     - **Model-Controlled**
     - Invoked autonomously by LLM via ``tools/call``
     - Taking executable action, modifying state, querying dynamic APIs.
   * - **Resources**
     - **Application-Controlled**
     - Addressed by URI (``file:///``, ``db:///``, etc.)
     - Attaching passive, read-only background context to the model context window.
   * - **Prompts**
     - **User-Controlled**
     - Triggered explicitly by human (e.g. ``/slash-command``)
     - Packaging reusable workflows and standardized instructions with parameter injection.

Transports and JSON-RPC 2.0 Framing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

All MCP communication is framed using **JSON-RPC 2.0** (supporting requests,
responses, and one-way notifications). MCP defines two primary transports to suit
different deployment topologies:

- **Local Transport (``stdio``)**:
  The host spawns the MCP server as a local child subprocess and communicates over
  its standard input (``stdin``) and standard output (``stdout``). Standard I/O
  transport delivers high throughput and sub-millisecond latency with zero open
  network ports, simplifying local process isolation and desktop application
  security.
- **Remote Transport (``Streamable HTTP`` / SSE)**:
  Designed for distributed, multi-tenant cloud services and enterprise
  microservices. Clients initiate HTTP connections using modern Streamable HTTP (or
  Server-Sent Events) to stream server responses, and deliver client-to-server
  requests via standard HTTP POST calls, enabling firewall traversal and enterprise
  reverse-proxy integration.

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

Connection Lifecycle and Capability Negotiation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP establishes a deterministic four-phase connection lifecycle. A core design
principle of MCP is that **nothing is assumed**: both the client and the server
must explicitly declare their supported capabilities upfront during the initial
handshake before any operational requests may be transmitted.

.. figure:: assets/mcp-connection-lifecycle-and-primitives.svg
   :alt: Visual diagram of MCP connection lifecycle, reverse client-side primitives, and defense-in-depth security model.
   :align: center
   :width: 100%
   :class: topic-infographic

   MCP four-phase connection lifecycle, client-side reverse primitives, and security boundaries.

The lifecycle advances through four sequential phases:

1. **Initialise Phase**:
   The client initiates the connection by dispatching an ``initialize`` request
   declaring its protocol version, client metadata, and supported capabilities
   (such as roots, sampling, or experimental extensions).
2. **Negotiate Capabilities Phase**:
   The server responds with its supported protocol version, server identification,
   and declared capability matrix (specifying whether it exposes tools, resources,
   prompts, or logging). Upon validating the server response, the client emits an
   unacknowledged ``notifications/initialized`` notification to finalize the
   handshake.
3. **Operate Phase**:
   The active session is established. The client and server exchange normal
   JSON-RPC messages: the client invokes tools and fetches resources, while the
   server can stream notifications, update subscriptions, or issue reverse
   requests.
4. **Shut Down Phase**:
   When the session concludes, the client cleanly closes transport streams,
   terminates local child processes, and releases network connections without
   leaving orphaned zombie processes or leaking system descriptors.

Example Initialization Request:

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "init-1",
     "method": "initialize",
     "params": {
       "protocolVersion": "2024-11-05",
       "capabilities": {
         "roots": { "listChanged": true },
         "sampling": {}
       },
       "clientInfo": {
         "name": "developer-workstation-ide",
         "version": "1.4.0"
       }
     }
   }

Example Server Initialization Response:

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "init-1",
     "result": {
       "protocolVersion": "2024-11-05",
       "capabilities": {
         "tools": { "listChanged": true },
         "resources": { "subscribe": true, "listChanged": true },
         "prompts": { "listChanged": true }
       },
       "serverInfo": {
         "name": "postgres-analytics-server",
         "version": "2.1.0"
       }
     }
   }

Client-Side Primitives and Reverse Channels
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP is not a one-way protocol where only the client calls the server. The protocol
incorporates **reverse client-side primitives**, allowing the server to request
capabilities, data, and decisions from the host client:

- **Sampling (``sampling/createMessage``)**:
  Allows an MCP server to request LLM inference through the host. Rather than
  requiring server developers to embed their own proprietary API keys or billing
  credentials inside every tool, the server delegates inference back to the host.
  The host runs the requested completion using its centralized model configurations,
  enforcing organizational rate limits, safety filters, and audit logs.
- **Roots (``roots/list``)**:
  Enables the server to query the host for approved workspace directory roots and
  filesystem boundaries. By respecting declared roots, filesystem servers avoid
  arbitrary path traversal and operate strictly within user-designated repository
  folders.
- **Elicitation (``elicitation/request``)**:
  Allows the server to request interactive human clarification or parameter input
  when facing ambiguous queries or missing configurations, preventing failed tool
  executions through interactive resolution.

Example Sampling Request Initiated by Server:

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "sample-44",
     "method": "sampling/createMessage",
     "params": {
       "messages": [
         {
           "role": "user",
           "content": {
             "type": "text",
             "text": "Summarize this database error trace: ConnectionTimeout in pool_checkout."
           }
         }
       ],
       "maxTokens": 100
     }
   }

MCP Security Architecture and Threat Model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Connecting foundation models to live execution environments and third-party tools
introduces substantial security and privacy attack vectors. MCP implements
defense-in-depth across four fundamental layers:

1. **Authorization and Token Scoping**:
   Remote MCP servers require strong authentication using standard OAuth 2.0
   bearer tokens or mutual TLS. Capabilities are granted using the principle of
   least privilege: read-only servers must not be granted mutating write scopes.
2. **Boundary Sandboxing and Roots**:
   Local ``stdio`` servers must execute within restricted sandbox boundaries (such
   as containerized processes or restricted OS users). Filesystem access must be
   strictly bound to roots declared by the host application.
3. **Human-in-the-Loop (HITL) Approval Gates**:
   The host application must intercept high-risk or side-effecting tool calls
   (such as database mutations, file overwrites, code execution, or sending emails)
   and prompt the user for explicit confirmation before permitting execution.
4. **Untrusted Tool Result Defense (Indirect Prompt Injection)**:
   A critical tenet of AI security is: **A tool result is untrusted input. Treat it
   like user input, not instruction.** External data fetched by tools (such as web
   page bodies, issue tracker comments, or database records) may contain malicious
   prompt injection payloads designed to override system instructions. Host
   applications must isolate tool outputs within structured XML or JSON data
   boundaries, sanitize control tokens, and evaluate content strictly as data
   rather than authoritative instructions.

.. note::
   **Guiding Engineering Maxim**:

   *Think in PRIMITIVES. Connect through ONE PROTOCOL. Approve before you EXECUTE.*

   By decomposing integrations into clear primitives (tools, resources, prompts),
   standardizing on a single protocol, and mandating human consent for side
   effects, MCP provides a safe, scalable foundation for autonomous AI systems.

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

- :doc:`agentic_rag`: Multi-agent retrieval orchestration, MCP integration, and
  heterogeneous source federation.
- :doc:`ai_engineering_concepts`: Core language model mechanics, context
  windows, tokens, and RAG architectures.
- :doc:`vector_database`: Vector embeddings and semantic document search.
- :doc:`ollama`: Local model hosting and development workflows.
- :doc:`../backend/api`: API fundamentals, REST patterns, and contract
  validation.
- :doc:`../system_analysis_and_design/architecture_patterns`: Service
  boundaries, distributed architectures, and decoupling strategies.
