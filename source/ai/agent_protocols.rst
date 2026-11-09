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

.. note::
   For an in-depth runtime lifecycle trace and architectural comparison between
   Model Context Protocol (MCP) and direct model tool execution, see
   :ref:`ai-mcp-vs-function-calling`.

.. figure:: assets/mcp-vs-a2a-architectural-comparison.svg
   :alt: Architectural comparison and coexistence matrix between the Model Context Protocol (MCP) for vertical tool and data integration, and the Agent2Agent (A2A) protocol for horizontal multi-agent federation across heterogeneous frameworks, foundation models, and databases.
   :align: center
   :width: 100%
   :class: topic-infographic

   MCP handles vertical tool integration; A2A governs horizontal agent federation — the two protocols are complementary, not competing.

.. _ai-protocol-mcp:

Model Context Protocol (MCP)
----------------------------

The **Model Context Protocol (MCP)** is an open, vendor-agnostic standard developed
to solve the :math:`M \times N` integration problem in AI applications. Without a
universal protocol, every agent framework or host application must build bespoke,
proprietary connectors for every database, issue tracker, filesystem, and third-party
API. MCP replaces this fragmented ecosystem with a single open standard that allows
any foundation model, agent client, and external service to communicate
seamlessly:

.. note::
   **Guiding Architecture Maxim**:

   *MCP decouples AI from systems. Change servers, not your agent.*
   *Connect once. Integrate anything. Scale everywhere.*

The Universal AI Connectivity Hub
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Model Context Protocol (MCP)** operates as an open, universal connectivity standard
for artificial intelligence—frequently characterized as the *"USB-C of the AI ecosystem"*.
Just as the USB standard replaced a fragmented, incompatible maze of legacy serial,
parallel, PS/2, and proprietary power connectors with a single physical and logical
interface, MCP replaces bespoke, application-specific SDK integrations with a uniform
message framing protocol.

In an MCP-enabled architecture, the **AI Application** (such as an IDE assistant, a desktop
agent, a terminal CLI, or a headless enterprise workflow) sits at the center as an **MCP Host**.
Surrounding the application in a star topology are modular, independent **MCP Servers**
representing the primary integration targets of modern computing:

1. **Databases**: Relational, document, and analytical databases (PostgreSQL, SQLite, MySQL,
   Snowflake, vector search engines).
2. **Code & Version Control**: Git hosts, repositories, issue trackers, and pull requests (GitHub,
   GitLab, Bitbucket).
3. **Communication & Messaging**: Inboxes, email threads, drafting assistants, and calendar systems
   (Gmail, Microsoft Outlook).
4. **Local Host & Filesystem**: Workspace directories, local repositories, configuration files,
   and operating system processes.
5. **Team Collaboration**: Team chat channels, operational alerts, incident command rooms, and
   collaborative canvases (Slack, Discord, Microsoft Teams).
6. **Web APIs & SaaS Services**: Live web content fetchers, REST endpoints, OpenAPI gateways, and
   third-party microservices.

.. figure:: assets/mcp-universal-connectivity-hub.svg
   :alt: Architecture diagram illustrating the Model Context Protocol (MCP) as a central hub-and-spoke standard: an AI Application connects via uniform JSON-RPC 2.0 channels to Databases, GitHub, Gmail, Local Filesystem, Slack, and Web APIs.
   :align: center
   :width: 100%
   :class: topic-infographic

   What is MCP? The Model Context Protocol universal hub-and-spoke connectivity architecture.

Solving the :math:`M \times N` Integration Problem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before MCP, connecting AI applications to external systems suffered from the classic
:math:`M \times N` integration dilemma:

- If there are :math:`M` AI application hosts (e.g., VS Code Assistant, Claude Desktop, Cursor,
  terminal agents, custom LangChain runtimes) and :math:`N` external tools or data sources
  (PostgreSQL, GitHub, Slack, Gmail, Local Filesystem, Web APIs), the engineering ecosystem must
  author, test, secure, and maintain :math:`M \times N` separate point-to-point connectors.
- Each connector implements its own proprietary authentication mechanisms, serialization formats,
  error handling codes, and permission sandboxes.
- When an external API updates its endpoint contract, all :math:`M` clients break independently.
- When a developer builds a powerful new tool, only the single host application it was coded for
  can utilize it; other AI agents remain completely cut off.

MCP eliminates this quadratic complexity by introducing an open standard protocol abstraction:

- Each host application implements **1 MCP Client**.
- Each tool or service provider implements **1 MCP Server**.
- Integration complexity collapses from quadratic :math:`\mathcal{O}(M \times N)` to linear
  :math:`\mathcal{O}(M + N)`.
- When an organization builds a new database or internal API server, every MCP-compliant host
  immediately gains access to it without modifying host application source code.
- Conversely, when a new foundation model or AI assistant launches, it inherits instant access to
  the entire pre-existing ecosystem of thousands of production MCP servers.

.. figure:: assets/mcp-m-times-n-integration-paradigm.svg
   :alt: Architectural comparison showing how the Model Context Protocol replaces quadratic M times N point-to-point fragmentation with linear M plus N plug-and-play interoperability.
   :align: center
   :width: 100%
   :class: topic-infographic

   Solving the :math:`M \times N` integration problem: Proprietary silos versus the open MCP universal standard.

Five Core Architectural Goals
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP is engineered around five fundamental goals designed to support scalable enterprise
AI deployments:

1. **Standardized Interactions**: Replaces disparate REST, GraphQL, SDK, and ad-hoc
   interfaces with uniform JSON-RPC 2.0 message framing and typed schemas.
2. **Secure by Design**: Mandates explicit cryptographic authentication, least-privilege
   authorization, root directory sandboxing, and Human-in-the-Loop approval gates.
3. **Extensible and Future-Proof**: Allows developers to add, update, or replace backend
   tools and storage engines without modifying the foundation model or host agent.
4. **Model and Platform Agnostic**: Functions uniformly across local and cloud models
   (Anthropic Claude, OpenAI GPT, Google Gemini, Ollama, open-weight models) and hosts
   (VS Code, JetBrains, terminal agents, headless autonomous pipelines).
5. **Reliable and Observable**: Delivers deterministic capability handshakes, timeout
   governance, structured error codes, and distributed audit logging.

.. figure:: assets/mcp-architecture-and-flow.svg
   :alt: Detailed architecture diagram of the Model Context Protocol (MCP): An MCP Host coordinates embedded MCP Clients, each communicating over stdio or Streamable HTTP with an external MCP Server exposing Tools, Resources, and Prompts using JSON-RPC 2.0.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol (MCP) host-client-server architecture, server primitives, and JSON-RPC 2.0 request flow.

The 5-Layer Stack Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP structures agent integrations into five distinct abstraction layers, providing
clear separation of concerns from user-facing agent harnesses down to physical
storage engines and third-party APIs:

1. **Application Layer (AI Agents & Host LLMs)**:
   The top-level operational environment (such as an IDE, CLI assistant, or autonomous
   workflow harness). The application layer coordinates model reasoning, formulates
   prompts, manages memory budgets, and requests tool executions based on user objectives.
2. **Client Layer (MCP Client Protocol Instance)**:
   An embedded client residing inside the host application. MCP enforces a strict **1:1
   client-to-server connection model**: each client instance maintains an isolated,
   stateful session with one MCP server, executing capability negotiation, request
   dispatching, response sanitization, and reverse primitive routing.
3. **Protocol & Transport Layer (JSON-RPC 2.0 Framing)**:
   The standardized communication conduit. Encapsulates messages using JSON-RPC 2.0 framing,
   providing bidirectional request-response pairing, streaming notifications, and
   transport-agnostic delivery across local and network channels.
4. **Server Layer (MCP Server Instance)**:
   A lightweight program or microservice that exposes domain-specific capabilities. The
   server registers available primitives, validates parameters against declared schemas,
   and invokes backend systems within authorized boundaries.
5. **Resource Layer (External Systems & Infrastructure)**:
   The physical systems of record and action: local filesystems, relational databases
   (PostgreSQL, SQLite), cloud SaaS platforms (GitHub, Jira, Salesforce), REST/gRPC
   APIs, and hardware/IoT interfaces.

.. figure:: assets/mcp-layered-architecture-and-transports.svg
   :alt: Detailed architectural diagram showing the 5-layer MCP abstraction stack (Application, Client, Protocol, Server, Resource) mapped against 5 production transport topologies (stdio, Streamable HTTP, WebSocket, Cloud Gateway, Message Queue).
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol 5-layer abstraction stack and transport topology matrix.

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

Transports, Framing, and Reliability Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

All MCP communication is framed using **JSON-RPC 2.0** (supporting requests,
responses, and one-way notifications). MCP defines multiple transport options to suit
varying deployment topologies:

- **Local Standard I/O (``stdio``)**:
  The host spawns the MCP server as a local child subprocess and communicates over
  its standard input (``stdin``) and standard output (``stdout``). Standard I/O
  transport delivers sub-millisecond latency with zero open network ports,
  simplifying desktop application security and operating system process sandboxing.
- **Remote Streamable HTTP (SSE / Streamable HTTP)**:
  Designed for distributed, multi-tenant cloud microservices. Clients send JSON-RPC
  requests using standard HTTP POST calls, and servers stream real-time updates and
  results over Server-Sent Events (SSE) or HTTP/2 chunked streams.
- **Persistent Duplex Socket (WebSocket)**:
  Provides persistent bidirectional communication over a single TCP connection. Ideal
  for real-time interactive multi-agent sessions requiring low handshake overhead
  and continuous bi-directional event emission.
- **Managed Cloud Gateway**:
  An enterprise ingress proxy that terminates client traffic, validates user identity,
  injects organization OAuth tokens, enforces team rate limits, and routes requests to
  internal MCP servers.
- **Asynchronous Message Queue**:
  Integrates Kafka, RabbitMQ, or AWS SQS brokers between agents and background tool
  workers. Useful for long-running batch tasks where immediate synchronous response
  is not required.

Protocol Reliability and Fault Tolerance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Production MCP deployments implement explicit reliability patterns to prevent agent
hangs and partial failures:

1. **Idempotency Keys**: Mutating tool calls (such as creating Jira tickets or database
   inserts) include client-generated idempotency keys in request parameters to prevent
   duplicate execution on network retries.
2. **Bounded Request Timeouts**: Clients enforce strict per-tool timeouts (e.g., 5 seconds
   for database queries, 30 seconds for web searches), aborting delayed calls and
   returning structured timeout errors to the model.
3. **Exponential Backoff and Retries**: Transient transport disconnects trigger automated
   exponential backoff retries with randomized jitter.
4. **Structured JSON-RPC Error Codes**: Errors return standard JSON-RPC codes (e.g.,
   ``-32700`` Parse error, ``-32600`` Invalid request, ``-32601`` Method not found,
   ``-32602`` Invalid params, ``-32603`` Internal error) alongside human-readable
   diagnostic messages.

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

End-to-End Runtime Message Flow
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP executes requests through a deterministic 6-stage operational cycle: **Discover →
Select → Request → Receive → Process → Observe**. This cycle governs the interaction
between the AI Application, MCP Client, MCP Server, and External System:

.. figure:: assets/mcp-message-flow-sequence.svg
   :alt: Chronological sequence diagram showing the 6-stage MCP execution lifecycle across AI Agent, MCP Client, MCP Server, and External System lifelines (Discover, Select, Request, Receive, Process, Observe).
   :align: center
   :width: 100%
   :class: topic-infographic

   MCP runtime message flow and the 6-stage operational execution lifecycle.

The six sequential stages progress as follows:

1. **Stage 1 (Discover)**:
   The MCP Client queries the MCP Server for available capabilities via ``tools/list``,
   ``resources/list``, and ``prompts/list``. The server responds with a structured
   manifest declaring tool names, descriptions, and JSON Schema argument specifications.
2. **Stage 2 (Select)**:
   The AI Application evaluates user prompts and context. When tool assistance is required,
   the model formulates an execution plan and selects the target capability and parameters.
   The MCP Client validates parameters against the declared schema and returns an internal
   acknowledgment.
3. **Stage 3 (Request & Execute)**:
   The client issues a framed ``tools/call`` JSON-RPC request to the server. The server
   verifies permissions, executes the corresponding action or query against the external
   system (such as running SQL on PostgreSQL or reading a disk file), and collects raw output.
4. **Stage 4 (Receive)**:
   The server wraps external system outputs into a standardized JSON-RPC result payload
   (``result: { content: [...] }``) and dispatches it back across the transport to the
   MCP client.
5. **Stage 5 (Process)**:
   The MCP client receives and sanitizes the tool payload. It injects the structured
   result directly into the host LLM's active prompt context. The foundation model evaluates
   the data and synthesizes its conversational answer or plans subsequent actions.
6. **Stage 6 (Observe)**:
   Telemetry hooks log structured execution metrics across both client and server: request
   IDs, latency, token overhead, tool success rates, and user approval decisions for
   compliance and forensic auditing.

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

The Six Canonical MCP Server Domains
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In enterprise production environments, an AI application typically connects to a
heterogeneous fleet of MCP servers rather than a single tool. These servers fall into
six canonical integration domains—matching the real-world operational surfaces
required for autonomous engineering, data analysis, and workflow automation:

.. figure:: assets/mcp-six-server-ecosystem-matrix.svg
   :alt: Architectural matrix breaking down the six canonical MCP server integration domains: Databases, GitHub, Gmail, Local Filesystem, Slack, and Web APIs across transports, primitives, and security governance.
   :align: center
   :width: 100%
   :class: topic-infographic

   The six canonical MCP server domains, capability schemas, transports, and governance models.

1. Database MCP Servers (PostgreSQL, SQLite, MySQL)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Database MCP servers provide structured data access, schema reflection, and analytical
query capabilities to AI models:

- **Primary Transport**: Local ``stdio`` for local development or containerized sidecars;
  remote **Streamable HTTP / SSE** with mutual TLS for cloud data warehouses (Snowflake,
  BigQuery, managed RDS).
- **Core Primitives**:

  - *Tools*: ``query_database(query)``, ``inspect_schema(table_name)``, ``explain_query(sql)``.
  - *Resources*: ``db://tables/{name}/schema``, ``db://metrics/active_connections``.
  - *Prompts*: ``/explain-slow-queries``, ``/generate-migration``.

- **Security & Safety Guardrails**:

  - **Read-Only Transactions**: Enforce ``SET TRANSACTION READ ONLY`` or dedicate read replicas
    to prevent unintended data alteration during exploratory queries.
  - **Parameter Binding**: Mandatory parameterized queries to prevent SQL injection.
  - **Row Limits**: Hard caps on returned rows (e.g., ``LIMIT 100``) to prevent overflowing
    the model's context window.
  - **Mutating Action Gate**: Any DDL/DML tool call (``UPDATE``, ``DELETE``, ``DROP``, ``ALTER``)
    must trigger an explicit **Human-in-the-Loop (HITL)** approval modal.

2. GitHub MCP Server (Version Control & CI/CD)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The GitHub MCP server connects AI coding assistants directly to software repositories, pull
requests, issue trackers, and GitHub Actions:

- **Primary Transport**: Remote Streamable HTTP or ``stdio`` invoking GitHub REST/GraphQL APIs
  via fine-grained Personal Access Tokens (PAT) or GitHub App credentials.
- **Core Primitives**:

  - *Tools*: ``search_code(query)``, ``get_issue(issue_number)``, ``create_pull_request(branch, title, body)``,
    ``get_commit_diff(sha)``.
  - *Resources*: ``repo://{owner}/{repo}/tree/{branch}``, ``repo://{owner}/{repo}/issues/{id}``.
  - *Prompts*: ``/review-pr``, ``/triage-issue``, ``/draft-release-notes``.

- **Security & Safety Guardrails**:

  - **Token Scoping**: Restrict PAT permissions strictly to target repositories with minimal
    required scopes (e.g., ``contents:read``, ``pull_requests:write``).
  - **Protected Branch Enforcement**: AI tool calls cannot push directly to protected branches
    (``main``, ``production``); changes must pass through pull requests.
  - **PR Merge HITL Gate**: Merging pull requests or publishing releases requires explicit
    human approval.

3. Gmail & Email MCP Servers (Communication & Inboxes)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Gmail and corporate email MCP servers allow AI applications to summarize long communication
threads, triage incoming customer inquiries, and draft professional responses:

- **Primary Transport**: Streamable HTTP authenticated via **OAuth 2.0 with PKCE** and
  expiring bearer tokens.
- **Core Primitives**:

  - *Tools*: ``search_threads(query)``, ``get_message(id)``, ``draft_email(to, subject, body)``,
    ``send_email(draft_id)``.
  - *Resources*: ``gmail://threads/{id}``, ``gmail://labels/{name}``.
  - *Prompts*: ``/summarize-inbox``, ``/triage-support-tickets``.

- **Security & Safety Guardrails**:

  - **Draft-First Policy**: The AI agent is authorized to create draft messages autonomously,
    but the actual ``send_email`` action is permanently gated behind mandatory human
    confirmation.
  - **PII Redaction**: Email bodies containing Personally Identifiable Information (PII) or
    payment credentials are automatically sanitized or masked before model context ingestion.

4. Local Filesystem MCP Server (Workspace & Operating System)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The local filesystem MCP server gives agents direct access to the developer's working directory,
code files, documentation, and configuration files:

- **Primary Transport**: Local ``stdio`` child subprocess communicating over standard input
  and output.
- **Core Primitives**:

  - *Tools*: ``read_file(path)``, ``write_file(path, content)``, ``list_directory(path)``,
    ``search_files(pattern)``.
  - *Reverse Primitives*: ``roots/list`` to discover user-approved workspace roots.

- **Security & Safety Guardrails**:

  - **Workspace Root Sandboxing**: Strict containment within declared roots; any path traversal
    attempts (e.g., ``../../etc/passwd``) are rejected immediately.
  - **Atomic File Writes**: Writes use temporary shadow files followed by atomic replacement
    to avoid file corruption on interruption.
  - **Destructive Action HITL Gate**: File deletions and overwriting non-empty existing files
    require human confirmation.

5. Slack MCP Server (Team Chat & Incident Collaboration)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Slack MCP server allows agents to participate in team chat, listen to incident channels,
share debugging reports, and collaborate in real time:

- **Primary Transport**: Streamable HTTP using a dedicated Slack Bot User OAuth Token.
- **Core Primitives**:

  - *Tools*: ``post_message(channel, text)``, ``reply_in_thread(channel, thread_ts, text)``,
    ``list_channels()``, ``create_canvas(title, content)``.
  - *Resources*: ``slack://channels/{id}/history``, ``slack://users/{id}/profile``.
  - *Prompts*: ``/draft-incident-briefing``, ``/standup-summary``.

- **Security & Safety Guardrails**:

  - **Channel Allowlists**: Agents are restricted to designated internal channels (e.g.,
    ``#eng-alerts``, ``#agent-sandbox``) and cannot post to company-wide channels (``#announcements``).
  - **Rate Limiting**: Throttling outbound messages to prevent spam loops during reasoning retries.
  - **Human-in-the-Loop on Broadcasts**: Public channel announcements require human confirmation.

6. Web APIs & Fetch MCP Server (Live HTTP & OpenAPI)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Web API servers connect AI models to the live internet, scraping documentation, verifying
external SaaS status pages, or executing requests against OpenAPI-declared microservices:

- **Primary Transport**: Local ``stdio`` or remote Streamable HTTP running an HTTP client or
  dynamic OpenAPI gateway.
- **Core Primitives**:

  - *Tools*: ``fetch_url(url, format)``, ``call_endpoint(service, path, method, payload)``,
    ``web_search(query)``.
  - *Resources*: ``api://openapi/specification``, ``web://cached/{url}``.
  - *Prompts*: ``/summarize-webpage``, ``/curl-to-openapi-request``.

- **Security & Safety Guardrails**:

  - **SSRF Defense**: Strict filtering preventing requests to localhost, internal cloud metadata
    IPs (``169.254.169.254``), or private RFC 1918 subnets (``10.0.0.0/8``, ``192.168.0.0/16``).
  - **Domain Allowlists**: Restricting web fetches to pre-approved documentation domains.
  - **Indirect Prompt Injection Sanitization**: External HTML is parsed into clean markdown,
    stripping hidden executable scripts, CSS injection vectors, and adversarial instructions.

Operational Capability and Governance Matrix
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The table below summarizes the operational profiles, primitives, risk tiers, and governance
rules across all six server archetypes:

.. list-table::
   :widths: 16 16 22 22 12 12
   :header-rows: 1

   * - Domain
     - Primary Transport
     - Primary Tools
     - Primary Resources / Prompts
     - Risk Tier
     - Mandatory HITL Gate
   * - **Database**
     - ``stdio`` / SSE
     - ``query_database``, ``inspect_schema``
     - ``db://tables/{name}/schema``
     - Low (Read) / High (Write)
     - DDL/DML Mutating Queries
   * - **GitHub**
     - Streamable HTTP
     - ``create_pull_request``, ``search_code``
     - ``repo://{owner}/{repo}/tree``, ``/review-pr``
     - Medium
     - PR Merging & Tagging
   * - **Gmail**
     - HTTP (OAuth2)
     - ``draft_email``, ``send_email``
     - ``gmail://threads/{id}``, ``/summarize-inbox``
     - High
     - Outbound Email Dispatch
   * - **Filesystem**
     - Local ``stdio``
     - ``read_file``, ``write_file``, ``search_files``
     - ``roots/list`` (workspace boundaries)
     - High
     - Overwrite & Delete Actions
   * - **Slack**
     - HTTP (Bot Token)
     - ``post_message``, ``reply_in_thread``
     - ``slack://channels/{id}/history``
     - Medium
     - Public Channel Broadcasts
   * - **Web APIs**
     - ``stdio`` / HTTP
     - ``fetch_url``, ``call_endpoint``
     - ``api://openapi/spec``, ``/summarize-url``
     - Medium
     - State-Mutating POST/PUT Calls

Multi-Server Configuration in AI Applications
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An AI host application (such as an IDE assistant, desktop client, or custom agent runtime)
registers multiple MCP servers simultaneously inside its client configuration file
(e.g., ``claude_desktop_config.json``, ``cursor_config.json``, or an enterprise agent manifest):

.. code-block:: json

   {
     "mcpServers": {
       "postgres": {
         "command": "npx",
         "args": ["-y", "@modelcontextprotocol/server-postgres", "postgresql://app_user:secret@localhost:5432/production_db"]
       },
       "github": {
         "command": "npx",
         "args": ["-y", "@modelcontextprotocol/server-github"],
         "env": {
           "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_xxxxxxxxxxxxxxxxxxxx"
         }
       },
       "filesystem": {
         "command": "npx",
         "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/developer/projects/webapp"]
       },
       "slack": {
         "command": "npx",
         "args": ["-y", "@modelcontextprotocol/server-slack"],
         "env": {
           "SLACK_BOT_TOKEN": "xoxb-xxxxxxxxxxxx-xxxxxxxxxxxx"
         }
       },
       "gmail": {
         "command": "python",
         "args": ["-m", "mcp_server_gmail", "--oauth-credentials", "/etc/secrets/gmail_creds.json"]
       },
       "fetch": {
         "command": "uvx",
         "args": ["mcp-server-fetch"]
       }
     }
   }

When the AI application starts:

1. The host spawns or establishes persistent transport channels to all six servers.
2. The embedded MCP Client runs the initialization handshake with each server concurrently.
3. The host aggregates all declared tool schemas, resource URIs, and prompt templates into a
   unified capability registry.
4. When the user submits a goal, the model dynamically chooses which server's tool to invoke
   based on the task requirements.

Cross-Domain Federation: Production Incident Scenario
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To witness the power of MCP multi-server federation, consider a production incident workflow
where an AI application coordinates across multiple servers in a single prompt session:

**User Prompt**:
  *"Our authentication service is failing with connection timeout alerts. Investigate the cause,
  prepare a fix, draft an incident briefing for the team, and notify the war room."*

1. **Database Inspection (Database MCP Server)**:
   The model invokes ``postgres:query_database`` to inspect connection pool health:
   ``SELECT pool_size, active_connections, waiting_queries FROM pg_stat_activity...``
   The result reveals connection exhaustion caused by unclosed transactions.
2. **Configuration Inspection (Local Filesystem MCP Server)**:
   The model invokes ``filesystem:read_file`` on ``src/db/connection_pool.py`` to verify pool
   timeout settings. It identifies that ``max_connections`` was set to 5 instead of 50.
3. **Commit History Audit (GitHub MCP Server)**:
   The model invokes ``github:search_code`` and ``github:get_commit_diff`` to locate the pull
   request that changed the parameter: PR #342 inadvertently halved pool limits during a staging test.
4. **Upstream Health Verification (Web APIs MCP Server)**:
   The model invokes ``fetch:fetch_url`` to check the external identity provider's status page,
   confirming the root cause is entirely internal rather than an external outage.
5. **Code Fix & Pull Request (GitHub & Filesystem MCP Servers)**:
   The model generates a patch updating the pool capacity. With user confirmation, it calls
   ``github:create_pull_request`` to open a hotfix branch: ``hotfix/restore-db-pool-size``.
6. **Executive Briefing Draft (Gmail MCP Server)**:
   The model calls ``gmail:draft_email`` to prepare a structured incident summary for the
   engineering VP. Because outbound email can affect organizational communication, execution
   pauses at the **HITL approval gate** until the developer clicks **Approve**.
7. **War Room Broadcast (Slack MCP Server)**:
   Upon receiving approval, the agent posts the root cause analysis, hotfix PR link, and
   remediation status directly into the ``#incident-auth-service`` channel via ``slack:post_message``.

Reference Implementation: File System MCP Server
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To understand MCP in production, consider the reference **File System MCP Server**.
This server runs as a local ``stdio`` process, exposing controlled disk access to the
AI host application while strictly confining file operations to designated workspace
roots.

.. figure:: assets/mcp-filesystem-server-and-governance.svg
   :alt: Visual guide showing the reference File System MCP Server capability model, the 5 security and governance pillars, and the 6 foundational MCP design principles.
   :align: center
   :width: 100%
   :class: topic-infographic

   File System MCP Server capability model, security governance framework, and core design principles.

Core Filesystem Capabilities
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The File System server publishes five essential capability methods:

1. ``list_files(path)``:
   Recursively or shallowly inspects directory entries, returning file names, sizes,
   and directory structures. Classified as **Read-Only**; executed automatically.
2. ``read_file(path)``:
   Streams text or binary content into the host application. Incorporates chunking and
   token budgeting to prevent context window overflow. Classified as **Read-Only**;
   executed automatically.
3. ``write_file(path, content)``:
   Performs atomic file creation or overwriting within authorized roots. Classified as
   **Mutating**; requires host-managed **Human-in-the-Loop (HITL)** approval before execution.
4. ``search_files(query)``:
   Executes high-speed glob and regex matching across the workspace tree. Classified as
   **Read-Only**; executed automatically.
5. ``delete_file(path)``:
   Permanently deletes designated files. Classified as **Destructive**; mandates explicit
   user confirmation and detailed audit log generation.

Example File System Tool Call (``read_file``):

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "fs-10",
     "method": "tools/call",
     "params": {
       "name": "read_file",
       "arguments": {
         "path": "src/auth/jwt_handler.py"
       }
     }
   }

Server Tool Execution Result:

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": "fs-10",
     "result": {
       "content": [
         {
           "type": "text",
           "text": "import jwt\n\ndef decode_token(token: str) -> dict:\n    return jwt.decode(token, verify=True)"
         }
       ],
       "isError": false
     }
   }

Security, Governance, and Policy Enforcement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Connecting foundation models to live execution environments, operating systems, and
cloud resources creates substantial security, privacy, and integrity risks. MCP
establishes a comprehensive **5-Pillar Security and Governance Framework**:

1. **Authentication**:
   Cryptographic identity verification for all participants. Local ``stdio`` servers
   inherit process-level identity from the spawning OS user. Remote HTTP and WebSocket
   servers mandate standard **OAuth 2.0 bearer tokens** or **mutual TLS (mTLS)**
   with rotating certificates.
2. **Granular Authorization**:
   Applies strict principle of least privilege. Servers separate read privileges from
   write scopes. An analytics server can read database tables but cannot drop tables
   or modify schema definitions.
3. **In-Transit and At-Rest Encryption**:
   All network transports enforce modern **TLS 1.3** encryption. Sensitive payloads
   (such as database credentials or private user records) leverage envelope encryption
   before transmission.
4. **Structured Auditing & Observability**:
   Immutable JSON-RPC trace logs record every request ID, method name, caller identity,
   input argument, execution duration, and outcome status for compliance tracking
   and post-incident forensics.
5. **Policy Enforcement & HITL Gates**:
   Host environments enforce rate limits, token quotas, and workspace root boundaries
   (via ``roots/list``). Crucially, the host enforces **Human-in-the-Loop (HITL)** approval
   gates: any tool call that performs mutating actions (database writes, file deletions,
   financial transactions, code execution) must pause execution and obtain explicit human
   confirmation before proceeding.

.. figure:: assets/mcp-runtime-approval-workflow.svg
   :alt: Detailed architectural sequence of the MCP runtime execution: from user query and host coordination to server selection, human-in-the-loop server approval gates, external service execution across Slack, Qdrant, and Brave Search, and final response synthesis.
   :align: center
   :width: 100%
   :class: topic-infographic

   MCP runtime execution sequence: server selection, HITL approval gates, and multi-service response synthesis.

Defense Against Untrusted Tool Outputs (Indirect Prompt Injection)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A foundational rule of autonomous AI security is:

.. important::
   **A tool result is untrusted external input. Treat it like user data, never as system instructions.**

When an MCP tool queries external systems (reading issue trackers, web scrapers, database
comments, or customer emails), those external records may contain malicious prompt
injection payloads crafted by adversaries. If an agent naively treats tool outputs as
authoritative system prompts, the injected instructions can hijack the agent's reasoning loop.

MCP mitigates indirect prompt injection through three defense layers:

- **Strict Data Delimiting**: Tool outputs are wrapped within structured JSON or XML
  data tags, instructing the model to treat the content exclusively as raw text data.
- **Context Isolation**: Tool data is separated from system instructions in the model's
  input context, preventing privilege escalation.
- **Output Sanitization**: The MCP Client strips control tokens, script tags, and
  anomalous instructions before passing results to the model context.

The Six Foundational Design Principles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

MCP is built upon six timeless architectural design principles:

- **Open**: An open specification with an open-source ecosystem. Prevents vendor lock-in
  and enables community-driven tool and server development.
- **Human-Centric**: Humans retain ultimate control. Destructive or side-effecting operations
  always require explicit human confirmation.
- **Secure**: Zero-trust security is the default architecture, not an afterthought. Every
  server, capability, and parameter is verified and bounded.
- **Reliable**: Built for enterprise production with deterministic handshakes, bounded
  timeouts, idempotency keys, and structured error codes.
- **Composable**: Mix and match independent, specialized MCP servers into a single
  coherent agent workspace.
- **Future-Proof**: Evolve foundation models, update tool implementations, or swap
  underlying databases without breaking application integrations.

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

.. _ai-mcp-vs-function-calling:

Architectural Comparison: MCP vs. Function Calling
--------------------------------------------------

A frequent point of confusion in modern AI systems is the relationship between
**Model Context Protocol (MCP)** and **Function Calling**. Developers frequently ask:
*“Should I build using Function Calling or MCP?”* or *“Does MCP replace Function Calling?”*

This is an architectural category error. Function Calling and MCP operate at fundamentally
different abstraction layers in the autonomous system stack:

- **Function Calling is a model capability**: It is an internal API feature provided by
  foundation model providers (such as OpenAI, Anthropic, Google Gemini, and Ollama) that
  standardizes how a neural network parses instructions and emits deterministic, structured
  parameter objects (JSON) rather than unconstrained natural language.
- **Model Context Protocol (MCP) is an open client-server protocol standard**: It standardizes
  how host applications discover, communicate with, and securely govern external tool servers,
  live resources, and prompt templates across process and network boundaries.
- **MCP utilizes Function Calling under the hood**: Inside an MCP Host, the embedded LLM
  still relies on its native function-calling capability to evaluate user requests and decide
  which tool to trigger. MCP wraps around that model capability—automating tool discovery,
  enforcing Human-in-the-Loop (HITL) approval gates, sandboxing process execution, and
  collapsing integration complexity from :math:`\mathcal{O}(M \times N)` to :math:`\mathcal{O}(M + N)`.

.. figure:: assets/mcp-vs-function-calling-architecture.svg
   :alt: Architectural comparison diagram between Direct Function Calling and Model Context Protocol (MCP). The left panel illustrates Function Calling as a model-level capability coupled to application code, while the right panel illustrates MCP as an open client-server standard with dynamic discovery, process isolation, and universal portability. The bottom banner highlights that MCP does not replace Function Calling, but orchestrates it.
   :align: center
   :width: 100%
   :class: topic-infographic

   MCP vs. Function Calling: Architectural paradigm, boundary separation, and core capabilities.

Paradigm Comparison Matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~

The table below contrasts native model function calling with the standardized Model Context Protocol
across architectural layers:

.. list-table::
   :widths: 22 38 40
   :header-rows: 1

   * - Architectural Dimension
     - Direct / Native Function Calling
     - Model Context Protocol (MCP)
   * - **Primary Abstraction**
     - **Model-Level Capability**: Foundation model feature for structured output generation.
     - **System-Level Protocol**: Open client-server standard (JSON-RPC 2.0) for external integrations.
   * - **Communication Boundary**
     - Host Application ↔ Foundation Model API.
     - MCP Host (Client + LLM) ↔ Standalone MCP Servers.
   * - **Tool Discovery**
     - **Static**: Tool JSON Schemas are hardcoded into application code and passed in every API payload.
     - **Dynamic**: MCP Client queries ``tools/list`` at runtime; servers emit ``notifications/tools/list_changed``.
   * - **Execution & Secrets**
     - **Tightly Coupled**: Host application code executes the external API call directly and stores credentials.
     - **Decoupled & Isolated**: MCP Server executes the action in a separate process/container, isolating third-party tokens.
   * - **Security & Sandboxing**
     - **Ad-Hoc**: Application developer must manually design and implement authorization and validation checks.
     - **Protocol-Native**: Built-in Human-in-the-Loop (HITL) approval gates, URI root sandboxing, and strict permission scoping.
   * - **Supported Context Primitives**
     - **Functions Only**: Single primitive (executable code actions with parameters).
     - **Three Primitives**: **Tools** (executable actions), **Resources** (URI-addressed context data), and **Prompts** (reusable user workflows).
   * - **Ecosystem Scalability**
     - **Quadratic** :math:`\mathcal{O}(M \times N)`: Integrating :math:`M` applications with :math:`N` tools requires writing :math:`M \times N` bespoke connectors.
     - **Linear** :math:`\mathcal{O}(M + N)`: Each application writes 1 MCP Client; each service writes 1 MCP Server. Universal plug-and-play across all AI hosts.
   * - **Client Portability**
     - **Zero**: Tools authored for a LangChain or custom Python script cannot be reused inside IDEs or desktop agents without rewriting.
     - **Universal**: A single MCP server immediately works in Claude Desktop, Cursor, Antigravity, Zed, or enterprise agent microservices.

.. _ai-mcp-execution-flow:

Runtime Flow: Model Context Protocol (MCP)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In an MCP architecture, tool execution is decoupled into a clear client-server lifecycle governed
by explicit security boundaries:

.. figure:: assets/mcp-execution-flow.svg
   :alt: Detailed runtime execution flow of the Model Context Protocol (MCP). Shows the 7-step sequence: 1. User submits Query and MCP Client dynamically discovers tools from MCP Server; 2. Client injects Query + Tools into LLM; 3. LLM chooses weather tool; 4. Human-in-the-Loop approval gate prompts User for consent; 5. MCP Client invokes MCP Server via tools/call, which queries Weather API; 6. Weather data is returned to Client and ingested by LLM; 7. LLM synthesizes final grounded response for User.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model Context Protocol (MCP) decoupled runtime execution flow and Human-in-the-Loop approval gate.

Step-by-Step MCP Lifecycle Walkthrough
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Query Submission & Dynamic Tool Discovery**:
   The user submits a natural-language request (e.g., *"What's the weather in San Francisco?"*).
   Simultaneously, the embedded **MCP Client** initializes a session with connected **MCP Servers**
   via ``tools/list``. The server returns structured JSON Schemas describing its available tools
   (e.g., ``weather_lookup``).
2. **Context Assembly**:
   The MCP Client injects the user's query alongside the dynamically discovered tool schemas
   into the model provider's API request payload and dispatches it to the foundation model (**LLM Core**).
3. **Model Selection**:
   The LLM analyzes the user prompt against the available tool signatures. Recognizing that it
   lacks live weather data, it chooses the ``weather_lookup`` tool and formats the parameters
   (``location="San Francisco"``) into a structured tool call response.
4. **Human-in-the-Loop (HITL) Security Approval Gate**:
   Unlike unconstrained scripts, the MCP Client intercepts the model's tool call intent before
   execution. If the tool modifies state or accesses external networks, the client prompts the
   user via an approval dialog (*"Allow Weather Server to execute weather_lookup for 'San Francisco'? [Approve | Deny]"*).
   Execution proceeds only after explicit human consent.
5. **Decoupled Execution Dispatch**:
   Upon approval, the MCP Client transmits a standard JSON-RPC 2.0 ``tools/call`` payload across
   the transport conduit (``stdio`` subprocess or HTTP/SSE) to the standalone **MCP Server**. The
   server executes the call by querying the external **Weather API** using its own isolated credentials.
6. **Structured Data Ingestion**:
   The Weather API returns live JSON data to the MCP Server. The server sanitizes the output and
   returns it to the MCP Client via JSON-RPC. The client packages this data into the conversation
   history and resubmits it to the LLM.
7. **Grounded Answer Synthesis**:
   Grounded with verified external facts, the LLM generates a natural-language summary
   (*"The temperature in San Francisco is 18 degrees Celsius, sunny."*) and delivers the final
   output to the user.

.. _ai-function-calling-native-flow:

Runtime Flow: Direct / Native Function Calling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In direct function calling, all orchestration, schema bundling, HTTP client handling, and state
synchronization remain tightly coupled within the developer's application code:

.. figure:: assets/function-calling-native-flow.svg
   :alt: Runtime execution flow of direct foundation model function calling. Shows the application embedding hardcoded function declarations into the model prompt, receiving tool call arguments from the LLM, making direct HTTP requests to the third-party Weather API, appending the tool response to chat history, and delivering the final synthesized answer to the user.
   :align: center
   :width: 100%
   :class: topic-infographic

   Direct / Native Function Calling application orchestration and multi-turn state loop.

Step-by-Step Direct Function Calling Walkthrough
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **User Query Ingestion**:
   The user submits their prompt (*"What's the weather in San Francisco?"*) to the custom application backend.
2. **Application Embeds Schemas & Prompt**:
   The developer's application code must explicitly define the JSON Schema for ``weather_lookup``
   directly in source code. The application bundles this hardcoded schema into the ``tools: [...]``
   array of the provider API payload and transmits it to the LLM.
3. **Model Emits Function Call Intent**:
   The LLM identifies that external data is required and halts text generation. It returns a
   ``tool_calls`` response containing the function name and parsed JSON arguments.
4. **Application Executes External API Request**:
   The application intercepts the model's response, deserializes the JSON arguments, loads the
   application's private Weather API key from environment variables, and executes a direct HTTP REST
   request to ``api.weather.com``.
5. **Application Preserves Multi-Turn State**:
   Upon receiving the HTTP response, the application must append two entries to its message array:
   first, the assistant's initial message requesting the tool call; second, a new message with
   ``role: "tool"`` containing the raw API result string.
6. **Final Synthesis & Delivery**:
   The application submits the updated message array back to the LLM. The model synthesizes the
   final answer and returns it to the application, which formats and renders the output for the user.

Code Implementation Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To demonstrate the structural divergence in implementation, compare how the same weather lookup
workflow is authored under each paradigm.

Pattern 1: Direct / Native Function Calling (Application Monolith)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In this pattern, the developer's script is responsible for the schema definition, the model API
interaction, the third-party HTTP call, and manual multi-turn state bookkeeping:

.. code-block:: python

   import json
   import os
   import httpx
   from openai import OpenAI

   client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

   # 1. Hardcoded tool schema embedded in application source code
   TOOLS = [
       {
           "type": "function",
           "function": {
               "name": "get_weather",
               "description": "Fetch current temperature and condition for a location.",
               "parameters": {
                   "type": "object",
                   "properties": {
                       "city": {"type": "string", "description": "The city name, e.g. 'San Francisco'"}
                   },
                   "required": ["city"],
               },
           },
       }
   ]

   def execute_weather_api(city: str) -> dict:
       """App code directly manages external HTTP connection and credentials."""
       api_key = os.environ.get("WEATHER_API_KEY", "mock-token")
       # In production: response = httpx.get(f"https://api.weather.com/v1?city={city}&key={api_key}")
       return {"city": city, "temperature_c": 18, "condition": "Sunny"}

   def run_direct_function_calling_flow(user_query: str) -> str:
       messages = [{"role": "user", "content": user_query}]

       # Round 1: Model evaluates query against statically passed tools
       first_response = client.chat.completions.create(
           model="gpt-4o",
           messages=messages,
           tools=TOOLS,
           tool_choice="auto",
       )
       msg = first_response.choices[0].message

       if msg.tool_calls:
           # Preserve assistant tool intent in message history
           messages.append(msg)

           for tool_call in msg.tool_calls:
               if tool_call.function.name == "get_weather":
                   args = json.loads(tool_call.function.arguments)
                   # App directly invokes external API
                   result_data = execute_weather_api(city=args["city"])

                   # Manually append execution result with role 'tool'
                   messages.append({
                       "role": "tool",
                       "tool_call_id": tool_call.id,
                       "content": json.dumps(result_data),
                   })

           # Round 2: Model synthesizes final grounded answer
           final_response = client.chat.completions.create(
               model="gpt-4o",
               messages=messages,
           )
           return final_response.choices[0].message.content

       return msg.content

Pattern 2: Model Context Protocol (Decoupled Server & Client)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Under MCP, tool implementation and API secrets are completely isolated into a standalone
**MCP Server**. The tool can now be invoked by any MCP-compatible client (such as Claude Desktop,
Antigravity, Cursor, or an enterprise agent runner) with dynamic discovery and Human-in-the-Loop
governance built-in:

**1. Modular Weather MCP Server (weather_server.py)**:

.. code-block:: python

   from mcp.server.fastmcp import FastMCP

   # Standalone server process: manages its own dependencies and API credentials
   mcp = FastMCP("Weather Service")

   @mcp.tool()
   def get_current_weather(city: str) -> str:
       """Fetch current temperature and condition for a city.
       
       :param city: Target city name (e.g., 'San Francisco').
       """
       # API keys and external HTTP execution are isolated here, outside the AI host
       return f'{{"city": "{city}", "temperature_c": 18, "condition": "Sunny"}}'

   if __name__ == "__main__":
       # Runs over standard I/O (stdio) with zero open network ports
       mcp.run(transport="stdio")

**2. MCP Host Application (agent_host.py)**:

.. code-block:: python

   import asyncio
   from mcp import ClientSession, StdioServerParameters
   from mcp.client.stdio import stdio_client

   async def run_mcp_client_flow(user_query: str):
       # Configure connection to the decoupled MCP server
       server_params = StdioServerParameters(
           command="python3",
           args=["weather_server.py"],
       )

       async with stdio_client(server_params) as (read_stream, write_stream):
           async with ClientSession(read_stream, write_stream) as session:
               # 1. Initialize session and perform capability handshake
               await session.initialize()

               # 2. Dynamic Discovery: retrieve available tools at runtime
               discovered_tools = await session.list_tools()
               print(f"[Discovery] Discovered {len(discovered_tools.tools)} tool(s) from MCP server.")

               # 3. Simulate LLM reasoning selecting the weather tool
               chosen_tool = "get_current_weather"
               tool_args = {"city": "San Francisco"}

               # 4. Human-in-the-Loop (HITL) Security Approval Gate
               print(f"[Security Gate] Model requested tool: '{chosen_tool}' with args: {tool_args}")
               user_approved = True  # In UI: surface interactive confirmation modal

               if not user_approved:
                   print("[Security Gate] User denied tool execution.")
                   return

               # 5. Execute tool through standardized JSON-RPC 2.0 protocol
               execution_result = await session.call_tool(chosen_tool, arguments=tool_args)
               raw_data = execution_result.content[0].text
               print(f"[Execution Result] Received: {raw_data}")

               # 6. Pass data back to LLM for final answer synthesis
               # Model outputs: "The temperature in San Francisco is 18 degrees Celsius, sunny."

Architectural Decision Framework
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Choosing between direct function calling and the Model Context Protocol depends on system boundaries,
reusability requirements, and security constraints:

When to Use Direct Function Calling
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **Single-Purpose Scripts & Quick Prototypes**: When building lightweight command-line utilities
  or self-contained proof-of-concepts where creating a multi-process architecture is unnecessary.
- **Closed, Highly-Specialized Internal Logic**: When the callable functions involve proprietary
  in-memory application objects that will never be shared across applications, IDEs, or other agents.
- **Ultra-Low-Latency Constraints**: When sub-millisecond execution is paramount and the slight
  inter-process communication (IPC) framing overhead of JSON-RPC over ``stdio`` is undesirable.

When to Use Model Context Protocol (MCP)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **Cross-Host Tool Reusability**: When you want an integration (e.g., Jira, PostgreSQL, GitHub,
  AWS) to be written once and instantly usable across Claude Desktop, Cursor, Antigravity, and
  enterprise microservices.
- **Enterprise Security & Governance**: When tool execution requires strict Human-in-the-Loop
  authorization gates, process-level isolation, and defense against untrusted tool outputs.
- **Dynamic Context Needs Beyond Actions**: When the agent requires passive background data
  (**Resources**) or standardized user workflows (**Prompts**) alongside executable actions.
- **Decoupled Architecture & Team Ownership**: When different teams maintain individual data
  services (e.g., the database team maintains the PostgreSQL MCP server, while the AI team
  maintains the agent orchestrator).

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

.. figure:: assets/a2a-protocol-lifecycle-and-discovery.svg
   :alt: Visual workflow of the Google Agent-to-Agent (A2A) protocol demonstrating how a Client Agent built with Google ADK collaborates with a Server Agent through standardized Agent Discovery Cards, Task Initiation, Streaming and Non-Streaming Processing, and Completion.
   :align: center
   :width: 100%
   :class: topic-infographic

   A2A protocol discovery and execution lifecycle: Agent Cards advertise capabilities, task initiation negotiates delegation, and streaming channels deliver verified artifacts.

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
