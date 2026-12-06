.. _ai-mcp:
.. _ai-protocol-mcp:

Model Context Protocol (MCP)
============================

The Model Context Protocol (MCP) defines a common way for an AI application
to connect to servers that provide tools, resources, and prompt templates.
The host application contains an MCP client; each server supplies
capabilities for a system such as a database, filesystem, or web service.
Compatible clients and servers can reuse this interface, subject to their
supported versions, permissions, and configuration.

.. figure:: assets/mcp-architecture-and-flow.svg
   :alt: An AI host contains an MCP client that exchanges JSON-RPC requests and results with an MCP server over stdio or Streamable HTTP. The host application manages permissions and tool use.
   :align: center
   :width: 100%
   :class: topic-infographic

   The host connects a model-driven application to an MCP server.

Version and compatibility
-------------------------

The current MCP specification is ``2026-07-28``. It introduces a stateless
protocol core: requests do not require the earlier ``initialize`` handshake
or a protocol session ID. Clients may call ``server/discover`` to learn a
server's capabilities, but discovery is optional. The release also adds
Multi Round-Trip Requests for interactions such as asking the user for missing
input, and moves long-running work into an extension.

Older clients and servers may implement protocol versions through
``2025-11-25``, which use the ``initialize`` / ``initialized`` handshake.
Check which version your client and server support before copying lifecycle
examples or enabling optional features. The old HTTP+SSE transport is
deprecated in the current release.

See the `2026-07-28 release notes
<https://blog.modelcontextprotocol.io/posts/2026-07-28/>`__ and the
`MCP specification changelog
<https://modelcontextprotocol.io/specification/2026-07-28/changelog>`__ for
version details.

.. legacy-anchor:: what-mcp-standardizes

MCP Standardized Capabilities
-----------------------------

MCP uses JSON-RPC messages to describe requests and results. A server can
offer three main capability types:

.. list-table:: MCP server capabilities
   :header-rows: 1
   :widths: 18 35 47

   * - Capability
     - Purpose
     - Example
   * - **Tools**
     - Operations the host may call after application-level checks.
     - Search an issue tracker or query a database.
   * - **Resources**
     - Data the host can read and use as context.
     - A document, record, or configuration file.
   * - **Prompts**
     - Reusable prompt templates with declared inputs.
     - A template for summarizing a release.

The host chooses which capabilities to expose to a model, validates requests,
applies authorization, and decides how results are used. MCP does not define
the backend service or make tool execution safe by itself.

.. figure:: assets/mcp-m-times-n-integration-paradigm.svg
   :alt: Multiple hosts and services can use a shared protocol, reducing the need for a separate custom connector for every host-service pair.
   :align: center
   :width: 100%
   :class: topic-infographic

   A shared protocol can reduce duplicate connector work; implementations still need configuration and testing.

Transports
----------

The current specification supports these common transports:

* **stdio:** A local host starts a server process and exchanges messages over
  its standard input and output. Keep standard output reserved for protocol
  messages; send diagnostics to standard error.
* **Streamable HTTP:** A remote client sends protocol messages to an HTTP
  endpoint. Apply ordinary service controls such as TLS, authentication,
  authorization, origin validation, rate limits, and request limits.

The transport affects deployment and security. A local process is not
automatically safe, and a remote server must authenticate and authorize
requests for its environment.

Typical tool-call flow
----------------------

The host coordinates the model and MCP client:

1. The client discovers or lists the server's available capabilities.
2. The host provides permitted tools to the model. The model may request a
   tool call with structured arguments.
3. The host validates the request and checks whether the user or application
   is authorized to perform the action.
4. The client sends a ``tools/call`` request. The server validates the input,
   performs its operation, and returns a result or error.
5. The host decides whether to show the result, provide it to the model, ask
   for review, or stop the workflow.

This is a common application flow, not a mandatory six-stage MCP lifecycle.
For the current stateless HTTP version, each request carries the information
needed to process it. A host may still maintain application state separately.

Optional and deprecated features
--------------------------------

MCP versions have differed in their support for server-initiated requests and
client-side capabilities. In the ``2026-07-28`` release, Multi Round-Trip
Requests (MRTR) replace earlier server-initiated requests for cases such as
elicitation. Roots, Sampling, and Logging are deprecated in that release;
check the specification and SDK documentation before using them in a new
implementation.

Do not assume the protocol itself will prompt for approval. A host can ask a
person to review a consequential tool call, but this is an application
control. See :doc:`mcp_servers_and_security` for implementation safeguards.

Related topics
--------------

* :doc:`mcp_wire_and_transports` covers messages, version discovery, and framing.
* :doc:`mcp_primitives_and_interaction` covers tool and resource contracts,
  notifications, and user input.
* :doc:`mcp_sdk_workflows` builds and verifies a local server and client.
* :doc:`mcp_servers_and_security` covers authorization and access control.
* :doc:`mcp_production` covers deployment, migration, and troubleshooting.
* :doc:`function_calling` explains model tool calls and how they relate to MCP.
* :doc:`agent_interaction` covers AG-UI and Agent2Agent (A2A).
* :doc:`../agents` explains agent loops and tool permissions.
