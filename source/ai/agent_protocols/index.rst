.. _ai-agent-protocols:

AI Agent Communication Protocols
================================

Applications can connect an agent to a user interface, model tools, external
services, or other agents. These protocols and API features address different
boundaries; choosing one does not automatically provide authorization or safe
execution.

.. figure:: assets/ai-agent-protocols-overview.svg
   :alt: AG-UI connects an agent runtime to an application interface, function calling connects a model API to application code, MCP connects a host to external servers, and A2A connects peer agents.
   :align: center
   :width: 100%
   :class: topic-infographic

   Choose a communication layer based on the systems that need to interact.

.. list-table:: Communication Protocol Guide Selection
   :header-rows: 1
   :widths: 22 38 40

   * - Need
     - Use
     - Responsibility
   * - Connect an agent to a product interface
     - AG-UI
     - Event-based messages between an agent runtime and a frontend.
   * - Let a model request application functions
     - Function calling
     - The model proposes a direct call or executes sandboxed code (Code Mode).
   * - Connect an application to reusable tools or data servers
     - MCP
     - A host and server exchange protocol-defined requests and results.
   * - Let separate agents exchange work
     - A2A
     - Agents discover capabilities and exchange messages or tasks.

.. toctree::
   :maxdepth: 1

   mcp
   mcp_wire_and_transports
   mcp_primitives_and_interaction
   mcp_sdk_workflows
   mcp_servers_and_security
   mcp_production
   function_calling
   agent_interaction
