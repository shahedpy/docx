Agent Interaction Protocols
===========================

AG-UI and Agent2Agent (A2A) address different connections. AG-UI carries
events between an agent runtime and a user-facing application. A2A lets
separate agents discover capabilities and exchange messages or tasks.

.. _ai-protocol-ag-ui:

Agent-User Interaction Protocol (AG-UI)
---------------------------------------

AG-UI defines an event-based interface between an agent backend and a
frontend. Events can report run status, message content, tool-call progress,
or application state. The frontend decides how to display those events and
what user actions to offer.

.. figure:: assets/ag-ui-interaction-and-hitl.svg
   :alt: A user sends input to an agent runtime. The runtime streams events to a frontend, which displays progress and returns user input.
   :align: center
   :width: 100%
   :class: topic-infographic

   AG-UI connects agent events to a product interface.

An application may use AG-UI to stream a response, show task progress, or
collect user feedback. AG-UI does not by itself define a permission system,
approval policy, or a safe way to display private model reasoning. Keep
authorization in the backend and show only information the product intends
users to see.

For event names, payloads, and client examples, see the `AG-UI documentation
<https://ag-ui.ai/en/technologies/ag-ui>`__.

.. _ai-protocol-agent2agent:

Agent2Agent Protocol (A2A)
--------------------------

A2A supports communication between independently implemented agents. A
client can discover an agent's published capabilities, send a message or
task, and follow task status or results. Use it when work crosses agent or
service boundaries; a single application with a few local tools may not need
an agent-to-agent protocol.

.. figure:: assets/a2a-protocol-lifecycle-and-discovery.svg
   :alt: A client discovers an agent's published capabilities, sends a task, follows its status, and receives a result or artifact.
   :align: center
   :width: 100%
   :class: topic-infographic

   A2A provides a shared way to discover and exchange work between agents.

The A2A specification defines protocol methods and bindings, while each agent
still controls its own implementation, authentication, authorization, and
available actions. Agree on task ownership, data scope, timeout behavior, and
failure handling before connecting agents. Review the `A2A specification
<https://a2a-protocol.org/latest/specification/>`__ for supported message
formats and transports.

Choosing between AG-UI and A2A
------------------------------

.. list-table:: Select the boundary you need
   :header-rows: 1
   :widths: 25 38 37

   * - Need
     - Protocol
     - Typical peer
   * - Stream progress or interaction to a product interface
     - AG-UI
     - Agent runtime ↔ frontend
   * - Delegate work to a separately operated agent
     - A2A
     - Agent ↔ agent service
   * - Give an agent access to external tools or data
     - MCP
     - Host application ↔ MCP server; see :doc:`mcp`.

Related topics
--------------

* :doc:`../agents` covers agent loops and tool permissions.
* :doc:`function_calling` covers model tool calls.
* :doc:`mcp` covers MCP servers and transports.
* :doc:`../agentic_rag` covers multi-source agentic retrieval.
