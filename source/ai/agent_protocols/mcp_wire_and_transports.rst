MCP Messages, Discovery, and Transports
=======================================

Start with :doc:`mcp` for the host, client, and server roles. The examples
below use specification revision ``2026-07-28``.

JSON-RPC 2.0
------------

A request carries ``jsonrpc: "2.0"``, an ID, a method, and any parameters.
An ID is a string or integer and must be unique among in-flight requests.
A response echoes the ID and carries either ``result`` or ``error``.
A notification carries a method and optional parameters without an ID and
expects no response. Keep HTTP status, JSON-RPC errors, and tool execution
errors distinct when diagnosing failures.

.. code-block:: json

   {
     "jsonrpc": "2.0",
     "id": 7,
     "method": "tools/call",
     "params": {
       "name": "lookup_status",
       "arguments": {"ticket_id": "SUP-100"},
       "_meta": {
         "io.modelcontextprotocol/protocolVersion": "2026-07-28",
         "io.modelcontextprotocol/clientCapabilities": {}
       }
     }
   }

Stateless Requests and Discovery
--------------------------------

The version and client capabilities travel in request metadata. A client can
optionally call ``server/discover`` to learn the supported revisions and
server capabilities before listing features. On unsupported-version error
``-32022``, intersect the returned versions with the client's supported
versions before retrying. For older servers, use the SDK's supported legacy
lifecycle or establish compatibility before attempting a call.

Local stdio
-----------

The host launches a child process and writes one UTF-8 JSON-RPC message per
line to stdin. The server writes protocol messages to stdout and sends
diagnostics to stderr. A startup banner on stdout can break message parsing.
Pin the executable, arguments, working directory, and dependency version.
Pass only the environment entries the process needs. For shutdown, close
stdin and wait for exit before terminating an unresponsive child.

Streamable HTTP
---------------

.. figure:: assets/mcp_transport_paths.svg
   :alt: stdio uses stdin and stdout, while Streamable HTTP sends POST requests and returns JSON or an SSE stream.
   :class: topic-infographic
   :width: 100%

   The transport determines framing and how responses are delivered.

Send one JSON-RPC message per POST. Advertise both ``application/json``
and ``text/event-stream`` in ``Accept``. The server can return a single
JSON result or stream events before the final response. An accepted
notification returns an empty HTTP 202. With this revision,
``MCP-Protocol-Version`` must match the request metadata. Use the routing
headers defined for the method, including ``Mcp-Method`` and, where
applicable, ``Mcp-Name``. Route only after validating header and body
consistency. Apply :doc:`mcp_servers_and_security` before exposing the endpoint.

See the `versioned specification <https://modelcontextprotocol.io/specification/2026-07-28>`__.
