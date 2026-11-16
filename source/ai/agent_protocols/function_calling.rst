.. _ai-protocol-function-calling:

Function Calling
================

Function calling (also called tool calling) lets a model return a structured
request for an application function. The application validates the request,
decides whether it is permitted, runs the function, and sends the result back
to the model. The model proposes a call; it does not execute the application
code itself.

The exact schema and response format depend on the model provider. This
feature is not a cross-provider communication protocol. For OpenAI's current
request and response formats, see the `Function Calling guide
<https://developers.openai.com/api/docs/guides/function-calling>`__.

.. figure:: assets/function-calling-execution-loop.svg
   :alt: An application provides function definitions to a model, validates and executes a returned call, then sends the result back for a response.
   :align: center
   :width: 100%
   :class: topic-infographic

   The application owns function execution and the tool-call loop.

Typical flow
------------

1. Define the functions the model may request, including argument schemas.
2. Send the user request and permitted function definitions to the model.
3. If the model returns a function call, validate its name and arguments.
4. Check authorization and any required review before running the function.
5. Return the result to the model, or stop with a useful error.
6. Continue until the model returns a final response or the application reaches
   a configured limit.

Applications should treat model-produced arguments as untrusted input. Validate
them in code, apply access checks where the action is executed, and set bounds
for retries, timeouts, and output size.

.. _ai-direct-vs-programmatic-tool-calling:

Direct vs. Programmatic Tool Calling (Code Mode)
------------------------------------------------

When designing agents that interact with APIs and external tools, developers
select between two primary execution paradigms: **Direct Tool Calling**
(standard conversational multi-turn JSON-RPC function calling) and
**Programmatic Tool Calling** (often termed **Code Mode** or program-aided tool
execution).

Both paradigms execute the same underlying API endpoints against host services,
but they structure the orchestration loop, network round-trips, context token
usage, and data transformation in fundamentally distinct ways.

.. figure:: assets/direct-vs-programmatic-tool-calling.svg
   :alt: Direct tool calling runs multiple conversational round-trips with intermediate payloads entering model context, while programmatic tool calling executes generated code in a sandbox, keeping raw payloads local and returning only compact results.
   :align: center
   :width: 100%
   :class: topic-infographic

   Direct vs. programmatic tool calling: comparing conversational multi-turn round-trips against sandboxed code execution.

.. _ai-direct-tool-calling:

Direct Tool Calling (Native Round-Trips)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In **Direct Tool Calling**, the model orchestrates each tool execution step
through conversational turns with the host application:

1. **Schema Declaration**: The application declares available tools with JSON
   Schema argument specifications in the initial request.
2. **Model Intent Emission**: When the model requires external data or action,
   it halts text generation and returns a structured ``tool_calls`` payload.
3. **Application Execution & Context Accumulation**: The host executes the
   function, receives the raw payload (e.g., unparsed JSON, database records,
   or log lines), and appends a ``role: "tool"`` message to the conversation
   history.
4. **Follow-Up Reasoning Turn**: The updated message history—including system
   prompts, past conversation turns, tool schemas, and raw payloads—is sent
   back to the model for subsequent token generation.
5. **Parallel Calling**: Modern frontier models can issue parallel tool calls in
   a single turn (e.g., dispatching queries across multiple database tables
   simultaneously). However, every returned payload must still travel across the
   network into the model's prompt context for downstream reasoning.

.. _ai-programmatic-tool-calling:

Programmatic Tool Calling (Code Mode / Sandboxed Execution)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In **Programmatic Tool Calling** (Code Mode), the foundation model does not
request tool invocations one conversational turn at a time. Instead, it writes an
executable program (typically Python or TypeScript) that orchestrates tools as
callable client SDK functions inside an isolated execution sandbox:

1. **Single-Turn Synthesis**: Given the goal, available tool APIs, and required
   output format, the model generates an end-to-end program.
2. **Sandboxed Orchestration**: A secure sandbox (e.g., gVisor, WebAssembly, or
   ephemeral container) executes the script. The script invokes backend APIs
   locally via client libraries.
3. **In-Memory Filtering & Transformation**: Looping, error handling, parallel
   fetches (e.g., via thread pools or ``asyncio.gather``), conditional branching,
   and data transformations execute entirely within sandbox memory.
4. **Compact Result Transmission**: Only the script's final return value, printed
   output, or aggregated metric is returned to the model's context history.

Case Study: Aggregating Multi-Project Build Failures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Consider an engineering agent asked: *"Which project had the most failed runs
yesterday?"*

The agent has access to two tools:

* ``list_projects() -> list[str]``: Discovers active project IDs (returns ``["A", "B", "C"]``).
* ``get_runs(project: str, date: str) -> list[dict]``: Fetches run records containing run ID, timestamp, status, and diagnostic logs.

Assume five runs occurred per project yesterday:

* **Project A**: 3 succeeded, 2 failed
* **Project B**: 1 succeeded, 4 failed (worst)
* **Project C**: 4 succeeded, 1 failed

Comparison of Execution Paths
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Execution path comparison
   :header-rows: 1
   :widths: 20 40 40

   * - Phase
     - Direct Tool Calling
     - Programmatic Tool Calling (Code Mode)
   * - Turn 1
     - Model requests ``list_projects()``. Host executes API and returns ``['A', 'B', 'C']``.
     - Model outputs a Python script defining the entire discovery, parallel fetch, filter, and aggregation pipeline.
   * - Turn 2
     - Model receives project list and issues 3 parallel calls: ``get_runs("A")``, ``get_runs("B")``, ``get_runs("C")``.
     - Sandboxed script runs: calls ``list_projects()``, runs 3 parallel ``get_runs()`` calls, filters failed records in RAM, and computes summary: ``{"A": 2, "B": 4, "C": 1}``.
   * - Turn 3
     - 15 full run records (including metadata and logs) stream into the model's context. Model counts failures using probabilistic token prediction and answers: *"Project B: 4 failures"*.
     - Model receives concise summary (``{"A": 2, "B": 4, "C": 1}``) and immediately outputs: *"Project B: 4 failures"*.
   * - Model Inferences
     - **3 LLM API calls**
     - **1–2 LLM API calls**
   * - Context Payload
     - **Large**: All 15 raw run records occupy context window tokens.
     - **Minimal**: Only the aggregated summary counts enter model context.
   * - Backend API Calls
     - **4 calls** (1 list + 3 fetch)
     - **4 calls** (1 list + 3 fetch)

Code Patterns Comparison
~~~~~~~~~~~~~~~~~~~~~~~~

Direct Tool Calling Loop (Python Orchestrator)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import json
   from openai import OpenAI

   client = OpenAI()

   # Step 1: Initial call to discover projects
   messages = [{"role": "user", "content": "Which project had the most failed runs yesterday?"}]
   tools = [list_projects_tool_def, get_runs_tool_def]

   response_1 = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
   tool_call_1 = response_1.choices[0].message.tool_calls[0]

   # Host executes list_projects
   project_ids = list_projects()  # ['A', 'B', 'C']
   messages.append(response_1.choices[0].message)
   messages.append({
       "role": "tool",
       "tool_call_id": tool_call_1.id,
       "content": json.dumps(project_ids),
   })

   # Step 2: Model requests parallel run records
   response_2 = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
   messages.append(response_2.choices[0].message)

   for call in response_2.choices[0].message.tool_calls:
       args = json.loads(call.function.arguments)
       runs = get_runs(project=args["project"], date=args["date"])
       # Full run records (15 items) appended to conversational context!
       messages.append({
           "role": "tool",
           "tool_call_id": call.id,
           "content": json.dumps(runs),
       })

   # Step 3: Model inspects all 15 records in context and counts failures
   final_response = client.chat.completions.create(model="gpt-4o", messages=messages)
   print(final_response.choices[0].message.content)

Programmatic Tool Calling (Sandboxed Script Execution)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The model writes a self-contained program that executes inside an isolated
sandbox environment:

.. code-block:: python

   import json
   from collections import Counter
   from concurrent.futures import ThreadPoolExecutor
   from host_tools import list_projects, get_runs

   # 1. Discover projects
   projects = list_projects()

   # 2. Fetch runs concurrently in thread pool
   def fetch_project_runs(proj):
       return proj, get_runs(project=proj, date="yesterday")

   with ThreadPoolExecutor() as executor:
       project_runs = dict(executor.map(fetch_project_runs, projects))

   # 3. Deterministic filtering in memory (no token usage)
   failed_counts = {
       proj: sum(1 for r in runs if r.get("status") == "failed")
       for proj, runs in project_runs.items()
   }

   # 4. Return only compact aggregation to model
   worst_project, max_failures = max(failed_counts.items(), key=lambda item: item[1])
   print(json.dumps({
       "summary": failed_counts,
       "worst_project": worst_project,
       "max_failures": max_failures,
   }))

Architectural Trade-Off Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Architectural comparison of tool calling models
   :header-rows: 1
   :widths: 22 39 39

   * - Evaluation Dimension
     - Direct Tool Calling
     - Programmatic Tool Calling (Code Mode)
   * - Model Inferences & Latency
     - High latency overhead from sequential LLM round-trips for each decision step.
     - Low latency: single-turn generation followed by local execution at native code speeds.
   * - Context Token Consumption
     - High: raw logs, payloads, and intermediate JSON schema structures accumulate in context.
     - Low: intermediate raw payloads remain in sandbox RAM; only compact results return to prompt.
   * - Computational Accuracy
     - Probabilistic: counting, filtering, and arithmetic are performed via next-token prediction.
     - Deterministic: arithmetic, filtering, sorting, and loops execute via the language interpreter.
   * - Backend API Traffic
     - Identical: same 4 API calls are issued to backend endpoints.
     - Identical: same 4 API calls are issued to backend endpoints.
   * - Infrastructure Requirements
     - Minimal: requires only standard model API client and host dispatcher.
     - Substantial: requires secure execution sandbox (e.g., gVisor, WebAssembly, Firecracker).
   * - Error Recovery
     - Model-driven: errors return as tool messages; model generates next corrective call.
     - Code-level: exception handling, try/except blocks, and retry loops execute inside the script.
   * - Security Attack Surface
     - Prompt injection and parameter tampering through untrusted tool response text.
     - Sandbox escape, resource exhaustion (CPU/RAM loops), and lateral network traversal.

When to Choose Each Model
~~~~~~~~~~~~~~~~~~~~~~~~~

Use Direct Tool Calling when:

* The task involves a single discrete lookup or mutation (e.g., getting current weather or updating one database record).
* Human-in-the-loop (HITL) authorization is required between individual steps before performing actions.
* The application runs in a lightweight client (e.g., mobile or edge browser) without code execution infrastructure.
* Tool outputs are small, unstructured, or naturally textual.

Use Programmatic Tool Calling (Code Mode) when:

* The workflow involves multi-step data pipelines (fetch → filter → sort → aggregate → compute).
* Datasets are large or verbose (e.g., server logs, bulk database rows, document chunks) where streaming raw records would overwhelm context limits or inflate costs.
* Exact mathematical or algorithmic calculations are required (e.g., statistical formulas, financial tallies, cryptographic hashes).
* Complex control flow (loops, parallel calls with rate limiting, fallbacks) is easier to express and debug in code than across multi-turn prompts.

.. _ai-mcp-vs-function-calling:

Function calling and MCP
------------------------

Function calling and the Model Context Protocol address different boundaries:

.. list-table:: Choose by integration boundary
   :header-rows: 1
   :widths: 24 38 38

   * - Integration Aspect
     - Function calling
     - MCP
   * - Integration Boundary
     - Between a model API and application code.
     - Between a host application and an external server.
   * - Contract Scope
     - How a model request can name a function and provide arguments. Formats vary by provider.
     - How compatible clients and servers exchange protocol requests and results.
   * - Execution Owner
     - The application or service that owns the function.
     - The MCP server after a client request; the host still controls the model workflow.
   * - Control Placement
     - Validate, authorize, and review in application code.
     - Validate, authorize, and review in the host and server implementation.

They can be used together: a host may present MCP server tools to a model by
using its provider's function-calling feature, then route an accepted call to
the MCP client. Neither mechanism provides authorization or human approval by
itself.

.. _ai-mcp-execution-flow:

MCP tool execution
~~~~~~~~~~~~~~~~~~

The host discovers or lists available server capabilities, supplies permitted
tools to the model, validates the model's requested action, and sends a
``tools/call`` request when allowed. The server performs the operation and
returns a result or error. The host decides how to use the result. See
:doc:`mcp` for protocol versions and the current request flow.

.. _ai-function-calling-native-flow:

Direct function execution
~~~~~~~~~~~~~~~~~~~~~~~~~

An application can also define functions directly without MCP. It sends
provider-specific tool definitions to the model, validates a returned call,
runs application-owned code, and returns the result using the provider's API
format. This can be a good fit when the application owns a small, fixed set of
functions. MCP can help when several compatible hosts need to use the same
server capabilities.

Security and reliability checklist
-----------------------------------

* Expose only functions needed for the current task.
* Validate the function name, argument types, ranges, and referenced records.
* Enforce authorization in the function or service that performs the action.
* Require review for consequential writes or external communications when the
  application policy calls for it.
* Set limits for tool calls, retries, execution time, and returned data.
* Keep credentials in the trusted application environment, not in model-visible
  arguments or prompts.
* Isolate programmatic code execution in restricted sandboxes (e.g., WebAssembly,
  gVisor, microVMs) with dropped capabilities and no unauthorized host filesystem access.
* Restrict outbound network access from the sandbox to approved internal API
  gateways or mock endpoints.
* Enforce strict CPU, memory, process count, and execution time limits on generated
  code to prevent denial-of-service loops.
* Log outcomes safely, without recording secrets or unnecessary personal data.

Related topics
--------------

* :doc:`mcp` explains server capabilities, transports, and version differences.
* :doc:`mcp_servers_and_security` covers MCP server safeguards.
* :doc:`agent_interaction` covers AG-UI and Agent2Agent (A2A).
* :doc:`../agents` covers agent loops and tool permissions.
