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

.. _ai-mcp-vs-function-calling:

Function calling and MCP
------------------------

Function calling and the Model Context Protocol address different boundaries:

.. list-table:: Choose by integration boundary
   :header-rows: 1
   :widths: 24 38 38

   * - Question
     - Function calling
     - MCP
   * - Where does it operate?
     - Between a model API and application code.
     - Between a host application and an external server.
   * - What does it define?
     - How a model request can name a function and provide arguments. Formats vary by provider.
     - How compatible clients and servers exchange protocol requests and results.
   * - Who runs the function or tool?
     - The application or service that owns the function.
     - The MCP server after a client request; the host still controls the model workflow.
   * - How do you add controls?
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
* Log outcomes safely, without recording secrets or unnecessary personal data.

Related topics
--------------

* :doc:`mcp` explains server capabilities, transports, and version differences.
* :doc:`mcp_servers_and_security` covers MCP server safeguards.
* :doc:`agent_interaction` covers AG-UI and Agent2Agent (A2A).
* :doc:`../agents` covers agent loops and tool permissions.
