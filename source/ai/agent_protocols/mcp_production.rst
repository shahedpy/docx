MCP Production Operations
=========================

Start with :doc:`mcp_sdk_workflows` and
:doc:`mcp_servers_and_security`.

Connecting Servers to Hosts
---------------------------

For stdio, configure the host with an executable, arguments, and a
restricted environment. Use absolute paths when the host starts outside
your shell. For Streamable HTTP, configure the MCP endpoint URL and the
host's supported authorization flow. Verify discovery, one read-only
operation, and the expected behavior for an unauthorized user before
making the server available to a wider group.

Deploying Remote Servers
------------------------

Terminate TLS at the ingress and forward MCP headers and streamed
responses. Configure buffering and idle timeouts for the streams you
support. Put readiness checks on a separate endpoint and keep domain
data and durable idempotency records in shared backing services.
When draining a replica, let active requests finish within a bounded
window and refresh affected subscriptions on reconnect. Record method,
latency, outcome, and trace ID in telemetry and redact credentials and
private arguments.

Registries, Gateways, and Extensions
------------------------------------

A registry publishes metadata for discovering servers. Review the
publisher, artifacts, permissions, and supported transports before
installing a listed server. A gateway can centralize routing and
telemetry, while the server remains responsible for tenant and object
authorization. Check identity propagation at every hop and prevent
shared caches from serving caller-specific data. Negotiate extensions
such as Tasks or MCP Apps explicitly, and provide an intelligible fallback
when the peer lacks the feature.

Agent Framework Integration
---------------------------

Map MCP tool schemas into the framework's model tool format. Namespace
names across servers, allowlist actions, and correlate each model tool
result with its original call. Keep confirmation, tool budgets, timeouts,
and retry decisions in the host. Pass only relevant parts of a tool result
back to the model.

:doc:`function_calling` covers the model-to-host tool interface.
:doc:`mcp` covers the host-to-server interface.
:doc:`agent_interaction` explains A2A communication between agents that
operate independently. A single application can use all three boundaries.

Protocol Migration
------------------

Inventory protocol revisions, transports, SDK major versions, and optional
capabilities independently. Preserve the earlier handshake for integrations
that still require it. Exercise both paths during a staged rollout. For
``2026-07-28``, move request context into metadata, migrate user-input
callbacks to multi round-trip exchanges, and shift monitoring to transport
and service metrics. Test mixed-version clients before retiring an earlier
endpoint. See the
`release notes <https://blog.modelcontextprotocol.io/posts/2026-07-28/>`__
for version-specific changes.

Troubleshooting Playbook
------------------------

.. figure:: assets/mcp_diagnostic_layers.svg
   :alt: Investigate transport and framing, then protocol version, then catalog and schema, then tool execution.
   :class: topic-infographic
   :width: 100%

   Start at the first layer where the expected behavior diverges.

.. list-table::
   :header-rows: 1

   * - Symptom
     - First check
   * - Local launch hangs
     - Check the executable, process stderr, and stdout framing.
   * - HTTP 401 or 403
     - Check the challenge, token audience and scopes, and origin policy.
   * - Unsupported revision
     - Compare supported versions and check HTTP header and metadata agreement.
   * - Tool missing
     - Inspect feature support, list pagination, caller access, and cached catalogs.
   * - Progress arrives in a burst
     - Check intermediary buffering and event-stream handling.
   * - Call timed out after a write
     - Look up its application operation ID before retrying.
