.. _ai-prompt-injection:
.. _ai-agent-guardrails:

Guardrails for RAG and Agents
=============================

Guardrails are checks and limits enforced around a model-powered application.
They protect different boundaries: the request, retrieved evidence, generated
answer, and any action an agent asks the host to perform. A check only covers
the boundary where it runs, so reliable systems combine several controls and
keep authorization in ordinary application code.

This guide connects prompt injection defense to retrieval isolation, grounding,
output validation, tool permissions, resource limits, and operational review.
The linked guides remain the detailed references for their individual
mechanisms.

Guardrails support several related goals: safer behavior, reliable outputs,
security, policy compliance, and bounded control over what an agent can access
or do. They are application controls around a model; a prompt that asks the
model to follow a rule is not, by itself, an enforcement boundary.

Control surfaces
----------------

Place each guardrail where the corresponding decision can be enforced. A
system can use several kinds together, and classification schemes differ; the
surfaces below are not mutually exclusive.

.. list-table:: Common guardrail control surfaces
   :header-rows: 1
   :widths: 19 45 36

   * - Surface
     - Typical controls
     - Main purpose
   * - Input
     - Authenticate the caller; validate type, size, and format; minimize or mask sensitive input; inspect for abuse or injection.
     - Keep unsupported or sensitive requests from entering the workflow.
   * - Context and retrieval
     - Apply tenant and document permissions before retrieval; track provenance, source trust, and freshness.
     - Prevent unauthorized or untrusted evidence from entering model context.
   * - Behavioral and policy
     - Define allowed task scope, business rules, and safe fallback paths; enforce important rules in application code.
     - Keep decisions within product intent without relying on prompt wording alone.
   * - Tool and action
     - Resolve tools from a server-side allowlist; authorize the caller; validate arguments, resource scope, and operation type.
     - Bound the real-world actions an agent can cause.
   * - Output
     - Parse against a schema; check business invariants, evidence, sensitive data, and content policy.
     - Prevent invalid or unsupported results from reaching users or downstream systems.
   * - Runtime
     - Limit steps, tool calls, time, tokens, concurrency, and spend; support cancellation and trace outcomes.
     - Stop runaway or anomalous execution and make it observable.
   * - Human review
     - Pause selected actions for an authorized person to approve, edit, or reject.
     - Add accountable judgment at high-impact or ambiguous decision points.

The distinction between **guardrails**, **AI safety**, and **alignment** is a
useful scope guide, not a universal taxonomy: guardrails are operational
controls in an application, AI safety covers a wider set of risks and
practices, and alignment concerns whether system behavior follows intended
goals and constraints. Product requirements determine which controls are
needed.

.. figure:: assets/guardrail-checkpoints.svg
   :alt: A request passes through five separate checkpoints: input validation, access-scoped retrieval, grounded generation, output validation, and action authorization. Policy rules and runtime monitoring span the full workflow.
   :align: center
   :width: 100%
   :class: topic-infographic

   Place each check at its enforcement boundary; policy and runtime controls
   span the full workflow.

Threat model and trust boundaries
---------------------------------

**Prompt injection** is untrusted text that tries to change an AI system's
behavior. It can arrive directly from a user or indirectly through a retrieved
page, uploaded file, message, memory, or tool result. A model processes both
instructions and data as tokens; prompt wording and delimiters cannot reliably
make hostile text harmless.

An agent adds an important consequence: model output may become a proposed
action. Tool output is also untrusted input when it returns to the model. Treat
the model as a useful but fallible component inside a system whose trusted
application code, data stores, and services own access decisions.

.. figure:: assets/prompt-injection-overview.svg
   :alt: Untrusted instructions can be embedded in a user request or external content; application-side permission and isolation controls constrain what the model can reach.
   :align: center
   :width: 100%
   :class: topic-infographic

   Both direct and indirect content can carry instructions aimed at the model.

Common attack paths include:

* A user asks the model to ignore its instructions or reveal protected content.
* A retrieved document contains visible or hidden instructions aimed at an AI
  reader.
* A tool result asks the agent to send data, call another tool, or change a
  record outside the original task.
* A harmless early turn sets up a later request that crosses a permission or
  data boundary.

HTML comments, hidden page text, encoded strings, and ordinary prose can all
carry untrusted instructions. Labeling or delimiting external content can help
the model interpret roles, but does not create a security boundary.

Prompt injection and jailbreak attempts overlap, but describe different parts
of the threat:

.. list-table:: Prompt injection and jailbreak attempts
   :header-rows: 1
   :widths: 23 38 39

   * - Term
     - Typical path
     - Defensive focus
   * - Prompt injection
     - Untrusted user or retrieved content attempts to influence how the agent interprets instructions or handles data.
     - Keep untrusted data separate from trusted policy; scope retrieval and enforce permissions outside the model.
   * - Jailbreak attempt
     - A request uses role-play, obfuscation, or repeated turns to elicit behavior outside product policy.
     - Combine content checks with explicit policy decisions and constrained tools; do not treat a detector as a complete defense.

Terminology varies, and a jailbreak may also be delivered as prompt injection.
Detection can flag likely attacks, but access control and action authorization
must remain effective when a detector misses one.

Enforce controls at each boundary
---------------------------------

Input validation
~~~~~~~~~~~~~~~~

Apply inexpensive, deterministic checks before model work: enforce request
size and format limits, authenticate the caller, apply per-user or per-tenant
rate limits, and reject unsupported inputs. Minimize sensitive data before it
reaches an external model or embedding service. A classifier can help detect
known attack patterns, but it adds cost and can miss new phrasing or block
benign requests; keep it as one signal rather than the sole barrier.

Run the cheapest checks first. Invoke more expensive model-based checks only
for requests that pass the basic limits and still need them.

Retrieval authorization and source trust
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Authorize retrieval before restricted content leaves the database. Apply
tenant, user, and document permissions as query-time filters or isolated
collections; do not retrieve broadly and ask the model to hide unauthorized
results. Where useful, assert the returned record scopes again before building
the model context. Include source ownership, provenance, freshness, and trust
metadata in the retrieval policy.

Review and quarantine untrusted sources during ingestion. For uploaded files,
validate type and size, scan as appropriate, and parse in a resource-limited
environment. See :doc:`Production RAG retrieval and generation
<../production_rag/retrieval_and_generation>`,
:doc:`RAG operations and privacy <../production_rag/operations>`, and
:doc:`web security threats <../../backend/web_security_threats>` for the
canonical implementation details.

Grounded generation
~~~~~~~~~~~~~~~~~~~

Pass only the evidence needed for the current question, along with source
identifiers that can be checked later. Define what the system should do when
retrieval is empty, weak, conflicting, or outside the caller's scope. Prefer a
clear abstention or a request for clarification to an unsupported answer.

A prompt can ask the model to use supplied evidence, but a second model's
grounding judgment is still a fallible signal. For consequential answers,
validate citations and claims against their sources or route uncertain cases
to an appropriate reviewer. See :ref:`ai-hallucinations` for answer reliability
and evidence checks.

Output validation
~~~~~~~~~~~~~~~~~

Parse model output against an explicit schema and enforce business rules after
parsing. Check that identifiers, enum values, URLs, and citations are valid for
the current caller and task. Scan the final response for sensitive data or
content the product must not return, and use a safe fallback when a check fails.
Do not pass unvalidated model text directly to a database query, shell,
template, or downstream parser.

Structured output guarantees shape, not truth or permission. For schema
patterns and parsing safeguards, see :ref:`ai-structured-outputs`.

Action authorization
~~~~~~~~~~~~~~~~~~~~

Treat each model tool call as an untrusted proposal. The host should resolve the
tool from a server-side allowlist, authorize the actual user for that action,
validate arguments and resource scope, and enforce those checks at the service
that performs the operation. Tool descriptions and model-selected arguments
must not grant permissions.

Separate read-only tools from tools that can write. Require an authorized human
approval for irreversible or high-impact actions, and show the reviewer the
specific action and arguments being approved. Recheck authorization when the
action executes. Keep tools narrow, use scoped credentials, and make retries
safe through idempotency where possible.

.. figure:: assets/agent-tool-authorization-boundary.svg
   :alt: A model proposes a tool call to an application host. The host checks the tool allowlist and caller, validates arguments and scope, then routes reads directly while consequential writes require an authorized human approval. Tool results return to the model as untrusted data.
   :align: center
   :width: 100%
   :class: topic-infographic

   The host owns tool execution, authorization, and review checkpoints.

For the tool request lifecycle and human review patterns, see
:ref:`ai-tool-calling` and :ref:`ai-human-in-the-loop`. For protocol-specific
server boundaries, see :doc:`MCP server security <../agent_protocols/mcp_servers_and_security>`.

.. figure:: assets/prompt-injection-defense-in-depth.svg
   :alt: Four complementary defense patterns for prompt injection: structural separation, least-privilege tool partitioning, isolation for untrusted content, and egress checks with human review.
   :align: center
   :width: 100%
   :class: topic-infographic

   These patterns can reduce risk, but application-side enforcement remains necessary.

Policy decisions and risk
-------------------------

Keep policy rules explicit, versioned, and testable. A decision should
consider the authenticated caller, requested operation, resource scope, data
sensitivity, and the action's impact and reversibility. The application
should return a clear outcome such as **allow**, **deny**, or **require
review**; approval must come from a person authorized to approve that action.

A numeric risk score can help route cases, but its inputs and thresholds are
product-specific. It does not grant access, prove a request is safe, or replace
authorization. Re-evaluate the policy when the action executes, since a
resource, permission, or approval may have changed while the request was
paused.

Human review is most useful for consequential writes, external communications,
sensitive data access, or uncertain cases. Show the reviewer the exact action
and arguments, retain the approval identity and decision, and define what
happens when approval times out. For durable pause and resume mechanics, see
:ref:`ai-human-in-the-loop`; autonomy levels are discussed in
:doc:`../agents`.

Bound resources and define failure behavior
--------------------------------------------

An agent loop needs explicit ceilings. Set limits for steps, tool calls, input
and output tokens, wall-clock time, concurrency, and spend. Apply request and
token limits by user or tenant; a request-count limit alone does not bound the
cost of a single large context. Use timeouts and cancellation for model and tool
calls, and expose limit failures clearly in logs and product behavior.

Decide what happens when a guardrail dependency is unavailable. Fail closed for
authorization, tenant isolation, sensitive data, and consequential actions.
For low-impact checks, a documented fail-open path may be appropriate if the
remaining controls still meet the risk policy. Avoid silently skipping a
required check.

The right behavior depends on the impact of a false allow and a false block.
Measure both catch rate and false-positive rate, then tune checks against
representative traffic and approved policy. A costly check that blocks many
legitimate users may be disabled in practice and protect no one.

Measure, log, and improve
-------------------------

Record enough sanitized evidence to diagnose a failure without turning logs
into a second source of sensitive data. A useful trace can include a request
identifier, model and policy versions, retrieved source identifiers, tool name
and redacted arguments, guardrail outcomes, latency, token use, and the final
failure or escalation reason. Avoid retaining raw prompts, retrieved text, or
responses unless the data policy and operational need justify it; redact
secrets and personal data before logging.

Build a regression corpus for direct and indirect injection, multi-turn setup,
poisoned documents, cross-tenant access, missing or conflicting evidence,
schema failures, sensitive output, unauthorized tools, and exhausted budgets.
Include expected denials and safe fallbacks, then run the corpus in CI and
before production releases. Add confirmed incidents as new cases and review
coverage with people familiar with the system's threat model.

Guardrail cost and operational fit
----------------------------------

.. list-table:: Typical guardrail cost and trade-offs
   :header-rows: 1
   :widths: 28 20 52

   * - Control
     - Typical cost
     - Useful role and limitation
   * - Length, schema, allowlist, and rate checks
     - Low
     - Deterministic and fast; catches only conditions that can be expressed as rules.
   * - PII, malware, or abuse detector
     - Low to moderate
     - Uses specialized detection; language and format coverage vary.
   * - Model classifier or grounding judge
     - Moderate to high
     - Handles fuzzy cases; can be slow, costly, and wrong.
   * - Human review
     - High latency
     - Provides accountable judgment for selected high-impact decisions.

Prefer building straightforward rules that encode application-specific policy,
such as caller authorization, resource scope, quotas, and schemas. Consider a
maintained specialist service for fast-changing detection tasks such as malware
scanning, and evaluate its data handling, coverage, bypass rate, latency, and
false positives before adoption. Do not delegate application permissions to a
detector.

Implementation options
----------------------

Frameworks can place checks at useful execution points, but they do not
automatically provide correct policy, data isolation, or authorization.
Choose components for the control they provide, then enforce application-owned
rules at the actual data and action boundaries.

.. list-table:: Examples of guardrail implementation components
   :header-rows: 1
   :widths: 24 42 34

   * - Component
     - Useful role
     - Boundary to keep
   * - `NVIDIA NeMo Guardrails <https://docs.nvidia.com/nemo/guardrails/latest/>`__
     - Programmable checks and flows for conversational applications.
     - Keep access control and consequential tool authorization in the host application.
   * - `Guardrails AI <https://github.com/guardrails-ai/guardrails>`__
     - Python validators for input or generated data, with configurable validation failure handling.
     - A validator can check content or structure; it does not authorize a user or resource.
   * - `LangChain middleware <https://docs.langchain.com/oss/python/langchain/guardrails>`__
     - Hooks around agent execution for checks such as PII handling and human approval.
     - Middleware behavior and persistence must be configured and verified for the deployed runtime.
   * - `Meta Llama Guard <https://llama.meta.com/purple-llama/>`__
     - Model-based safety classification for supported input or output categories.
     - A classifier is one signal; it is not a permission system or a guarantee of safe behavior.

These examples serve different purposes and are not interchangeable. For
workflow and retrieval framework trade-offs, see
:doc:`Selecting Frameworks for RAG and Agent Workflows <../framework_selection>`.
Review current documentation, supported versions, licenses, data handling, and
failure behavior before adopting a dependency.

Applied guardrail scenarios
---------------------------

Use a concrete task to decide where a control belongs:

.. list-table:: Example tasks and their enforcement points
   :header-rows: 1
   :widths: 25 38 37

   * - Task
     - Guardrail
     - Safe outcome when the check fails
   * - Customer support lookup
     - Authorize account data retrieval for the signed-in user; validate account identifiers.
     - Deny cross-account access and request a supported identifier.
   * - Refund or payment action
     - Check transaction limits, caller authority, idempotency, and approval policy before writing.
     - Pause for an authorized reviewer or reject; never infer approval from model confidence.
   * - Coding assistant
     - Restrict file and command access to an isolated workspace; require review for production changes.
     - Stop on an out-of-scope path or command and preserve a reviewable diff.
   * - Knowledge assistant
     - Enforce retrieval permissions and validate claims against permitted sources.
     - Abstain or ask for clarification when evidence is missing or conflicting.

The policy depends on the product and its operating context. For healthcare,
finance, and other regulated or high-impact workflows, have responsible domain
and compliance owners define permitted actions and the review path.

Common failure handling
-----------------------

.. list-table:: Failure cases and expected behavior
   :header-rows: 1
   :widths: 28 38 34

   * - Failure
     - Detection point
     - Response
   * - Unsupported factual answer
     - Grounding, citation, or source validation
     - Abstain, return a qualified answer, or route for review.
   * - Unauthorized tool request
     - Host-side caller, permission, and argument checks
     - Deny the call and record a sanitized reason.
   * - Repeated tool calls or excessive cost
     - Step, time, concurrency, or spend budget
     - Cancel the run and surface a bounded failure state.
   * - Guardrail dependency unavailable
     - Health check or request-time timeout
     - Fail closed for access and consequential actions; use a documented fallback for lower-impact checks.
   * - False-positive block
     - Evaluation and operational review
     - Capture a safe, redacted example and tune the check against representative cases.

Failure handling should be deterministic where possible and visible to both
the user and operators. Avoid silently dropping a required check or retrying
an action that may already have produced a side effect.

Production readiness review
---------------------------

Before enabling a RAG or agent workflow for real users, confirm that:

* Input size, request rate, token use, concurrency, time, and spend have limits.
* Sensitive data is minimized before external processing and redacted in logs.
* Retrieval authorization is applied before content reaches the model and is
  covered by isolation checks.
* Answers can abstain when evidence is missing, and citations are validated
  where the product requires them.
* Output is parsed and checked before it reaches downstream systems or users.
* Tools use an allowlist, caller authorization, argument validation, and
  approval for consequential actions.
* Guardrail failures have explicit, risk-appropriate behavior and are visible
  to operators.
* Adversarial and expected-denial cases run in the release process.

Related topics
--------------

* :doc:`../agents` covers agent loops, tool use, budgets, and human review.
* :doc:`../production_rag/index` covers retrieval, generation, and RAG
  operations.
* :doc:`output_reliability` covers structured outputs and answer validation.
* :doc:`../prompt_engineering` covers prompt structure and evaluation.
* :doc:`../agent_protocols/mcp_servers_and_security` covers MCP server controls.
