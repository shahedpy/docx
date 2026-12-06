MCP Primitives and Client Interaction
=====================================

Read :doc:`mcp_wire_and_transports` before working directly with protocol
messages. This page uses revision ``2026-07-28``.

Tool Definitions and Results
----------------------------

Discover tool definitions with ``tools/list`` and invoke a named operation
with ``tools/call``. Each tool provides an object input schema. Describe
units, identifier formats, limits, and side effects close to the relevant
fields. Treat annotations such as ``readOnlyHint`` and
``idempotentHint`` as descriptions supplied by the server. Keep approval
and access policy in trusted application code.

Return displayable blocks in ``content`` and machine-readable data in
``structuredContent``. If the tool advertises an ``outputSchema``,
validate structured results against it. A tool can report a recoverable
execution failure through ``isError: true`` with a short explanation the
caller can act on. Invalid protocol envelopes and undefined methods use
JSON-RPC errors. Keep internal exception details in private logs.

Resources and URI Templates
---------------------------

Use ``resources/list`` for concrete resources and
``resources/templates/list`` for parameterized URIs. Expand a template
such as ``tickets://support/{ticket_id}`` into a concrete URI before
calling ``resources/read``. Choose a URI that stays stable across
deployments. Validate the expanded identifier and caller's access when
reading. Resource contents can carry text or a base64 blob with a MIME type.
The host selects material to include in the conversation.

Prompts and Argument Completion
-------------------------------

Use ``prompts/list`` to populate a prompt picker and ``prompts/get`` to
render the chosen template with string arguments. Use
``completion/complete`` to suggest values for a prompt argument or resource
template variable. Filter suggestions by the caller's access, and let the
host display the rendered messages before submission.

Subscriptions and Change Notifications
--------------------------------------

With ``subscriptions/listen``, ask for specific list changes and resource
URIs. Track the subset the server acknowledges. On a tool-list change, fetch
the list again. On a resource update, reread the affected URI. Refresh
affected state after a dropped listener because notifications can be missed
during the gap.

Progress, Cancellation, Paging, and Caching
-------------------------------------------

* Include a progress token when the caller can display progress. Correlate
  notifications with that token and show the final result separately.
* With stdio, cancel by request ID using ``notifications/cancelled``.
  With Streamable HTTP, closing the request's SSE stream signals
  cancellation in this revision. Work already committed may remain committed.
* Feed each opaque ``nextCursor`` into the next list request until the server
  omits it. Bind server-generated cursors to the list query and caller scope.
* Honor ``ttlMs`` and ``cacheScope`` on cacheable responses. Use private
  caching for caller-dependent data, and invalidate entries on changes.

Multi Round-Trip Requests and Elicitation
-----------------------------------------

.. figure:: assets/mcp_input_round_trip.svg
   :alt: A server returns input_required, the host collects input, and a new request carries the original arguments, answers, and opaque state.
   :class: topic-infographic
   :width: 100%

   The first request ends before the host asks the user for input.

A tool call, resource read, or prompt fetch can return
``resultType: "input_required"`` with capability-compatible input requests.
The client obtains the answers and retries the original method with the
same arguments, a fresh JSON-RPC ID, ``inputResponses``, and any opaque
``requestState`` supplied by the server. Validate resumed state against
the original arguments, caller, and expiration. Use durable deduplication
for one-time mutations.

Form elicitation collects non-sensitive answers through the host. Handle
acceptance, decline, and dismissal explicitly. URL elicitation sends the
user to a clearly identified site for an out-of-band interaction such as
connecting an account. Check completion server-side when the client retries.

Sampling, Roots, and Logging
----------------------------

Sampling, roots, and protocol logging are deprecated in this revision.
Sampling delegated model requests to the host, roots described filesystem
scope, and protocol logging sent diagnostics to the client. For new designs,
use an explicitly configured model integration where needed, enforce
filesystem boundaries on the server, and collect diagnostics through stderr
or service telemetry. Consult the
`release notes <https://blog.modelcontextprotocol.io/posts/2026-07-28/>`__
for protocol changes.
