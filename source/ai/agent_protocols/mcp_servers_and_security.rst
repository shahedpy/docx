MCP Servers and Security
========================

MCP servers expose capabilities for external systems. The examples below are
common integration ideas, not a required server catalog or a guarantee that a
particular server provides each capability. Names, permissions, and setup vary
by implementation.

Common integrations
-------------------

.. list-table:: Example MCP integrations
   :header-rows: 1
   :widths: 23 39 38

   * - System
     - Example capabilities
     - Checks to plan
   * - Database
     - Read schema, run an approved query
     - Use parameterized queries, limit results, and separate read from write access.
   * - Code hosting
     - Search repositories, read issues, open a pull request
     - Scope credentials to the required repositories and review changes before merging.
   * - Email or chat
     - Search conversations, prepare a draft
     - Keep sending and broad announcements behind an application review step.
   * - Filesystem
     - List, search, or read selected files
     - Restrict access to intended directories and test path and symlink handling.
   * - Web service
     - Fetch public pages or call a documented API
     - Restrict network destinations and validate data returned by the service.

The MCP protocol describes how clients and servers exchange messages. It does
not define a universal permission system, sandbox, credential vault, or human
approval gate. The host application and server implementation must provide
appropriate controls for the environment.

Configure access deliberately
-----------------------------

Before connecting a server, confirm:

1. **Purpose:** Which task needs this server, and which operations are required?
2. **Identity:** Which user or service identity will the server use?
3. **Scope:** Can it read only the required repositories, folders, accounts,
   tables, or endpoints?
4. **Actions:** Are changes disabled by default? Which actions need review?
5. **Secrets:** Are credentials stored in the host's supported secret store or
   environment, rather than committed to configuration files or prompts?
6. **Network:** For remote servers, are TLS, authentication, origin checks,
   and destination controls configured?
7. **Updates:** Is the server version pinned or reviewed before it changes?

Host configuration formats differ. Follow the selected host's current
documentation and use placeholders in examples. Never paste a real database
URL, access token, or OAuth credential into a shared configuration file.

Security safeguards
-------------------

* **Enforce authorization in trusted code.** Check the caller and requested
  action at the application or service boundary. A prompt or tool description
  is not an access-control rule.
* **Use least privilege.** Prefer read-only credentials and narrow scopes. Add
  write permissions only for a defined need.
* **Validate every request.** Check argument types, lengths, paths, identifiers,
  query parameters, and destination URLs before performing an operation.
* **Review consequential actions.** The host may require a person to review
  file changes, messages, database writes, deployments, or purchases. Approval
  behavior belongs to the application; MCP does not require a particular UI.
* **Treat results as untrusted data.** A document, email, or webpage may include
  instructions aimed at the model. Delimiters, JSON, and HTML sanitization do
  not reliably prevent prompt injection. Keep system policy and authorization
  outside retrieved content.
* **Limit resource use.** Set request timeouts, output-size limits, rate limits,
  and bounded retries. Log enough to investigate failures while redacting
  secrets and sensitive content.
* **Test boundary cases.** Try unauthorized identities, revoked access,
  malformed arguments, path traversal, private network addresses, oversized
  results, timeouts, and duplicate requests.

Remote OAuth Authorization
--------------------------

.. figure:: assets/mcp_remote_authorization.svg
   :alt: The client discovers authorization metadata, obtains an access token with OAuth, and presents it to the server for scope and object checks.
   :class: topic-infographic
   :width: 100%

   The server applies resource-level authorization after validating the token.

For a protected HTTP endpoint, the server returns a bearer challenge that
points the client to protected resource metadata. The metadata identifies
the authorization server. The client discovers its OAuth endpoints and
uses the authorization-code flow with PKCE for interactive user access.
Include the MCP resource identifier in the authorization and token requests,
and send the access token in the Authorization header. Validate the issuer,
audience, expiration, and scopes at the MCP server before checking the
caller's access to the specific action and object.

Use a pre-registered client or a Client ID Metadata Document when the
authorization server supports that mechanism. Check compatibility in
installations that still rely on dynamic client registration. Store refresh
tokens securely and request the least scope required. If the MCP server
calls an upstream service, it uses separate credentials intended for that
service. Never forward an inbound MCP access token to an unrelated API.

See the versioned `MCP authorization specification
<https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>`__
for discovery, registration, and scope negotiation.

Related topics
--------------

* :doc:`mcp` explains MCP versions, capabilities, transports, and request flow.
* :doc:`function_calling` covers model-selected tool calls.
* :doc:`../ai_engineering_concepts/prompt_injection_security` covers prompt injection and application
  defenses.
