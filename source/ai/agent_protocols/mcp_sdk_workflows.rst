Building MCP Servers and Clients
================================

Review :doc:`mcp_primitives_and_interaction` before defining a public tool
contract. The examples expose the same read-only support lookup using the
official v2 SDKs. Run each in a separate project and commit its dependency lock.

Python Server
-------------

In a Python project managed by uv, install the SDK with
``uv add 'mcp>=2,<3'``. Save this as ``server.py``.

.. code-block:: python

   from mcp.server import MCPServer

   server = MCPServer("support")

   @server.tool()
   def lookup_status(ticket_id: str) -> str:
       """Look up the status of a support ticket by its exact identifier."""
       return "open" if ticket_id == "SUP-100" else "unknown ticket"

   if __name__ == "__main__":
       server.run()

Run ``uv run python server.py`` from the project. The process waits for
messages on stdin. Use the
`Python SDK documentation <https://py.sdk.modelcontextprotocol.io/>`__
for transport configuration and the v1 migration guide.

TypeScript Server
-----------------

In a Node project, run
``npm install @modelcontextprotocol/server@2 zod@4`` and
``npm install --save-dev tsx``. Save this as ``server.mts``.

.. code-block:: typescript

   import { McpServer } from "@modelcontextprotocol/server";
   import { serveStdio } from "@modelcontextprotocol/server/stdio";
   import * as z from "zod/v4";

   serveStdio(() => {
     const server = new McpServer({ name: "support", version: "1.0.0" });

     server.registerTool(
       "lookup_status",
       {
         description: "Look up the status of a support ticket by its exact identifier.",
         inputSchema: z.object({ ticket_id: z.string() }),
       },
       async ({ ticket_id }) => ({
         content: [{
           type: "text",
           text: ticket_id === "SUP-100" ? "open" : "unknown ticket",
         }],
       }),
     );
     return server;
   });

Launch it with ``npx --no-install tsx server.mts``. For HTTP deployment,
see the runtime adapters and handler examples in the
`TypeScript SDK <https://github.com/modelcontextprotocol/typescript-sdk>`__.

Python Client
-------------

Save this as ``client.py`` beside the Python server and run
``uv run python client.py``.

.. code-block:: python

   import asyncio
   import sys
   from pathlib import Path

   from mcp import Client, StdioServerParameters

   async def main() -> None:
       server = Path(__file__).with_name("server.py")
       target = StdioServerParameters(command=sys.executable, args=[str(server)])
       async with Client(target) as client:
           tools = await client.list_tools()
           assert any(tool.name == "lookup_status" for tool in tools.tools)
           result = await client.call_tool("lookup_status", {"ticket_id": "SUP-100"})
           assert not result.is_error
           print(result.content[0].text)

   if __name__ == "__main__":
       asyncio.run(main())

Testing and Debugging
---------------------

Run the handler with known and unknown IDs, then check tool discovery and
the result through the real transport. Use the
`MCP Inspector <https://github.com/modelcontextprotocol/inspector>`__ to
launch a local server, inspect advertised schemas, and invoke a tool.
Add integration cases for malformed arguments, transport interruption, and
permissions using controlled fixtures. For deployment checks, use
:doc:`mcp_production`.

Designing Tools for Language Models
-----------------------------------

Use names that express intent and a bounded schema for each operation.
Describe when to use the tool, valid inputs, result limits, and side
effects. Separate search from mutation so the host can apply different
approval policies. Return stable identifiers for follow-up operations.
For a write, test repeated delivery and use an application idempotency
key where appropriate.
