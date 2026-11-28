.. _ai-practical-workflows:

Practical AI Workflows: From Prompt to Product
==============================================

Use AI to complete a defined piece of work: choose suitable tools, direct
them clearly, connect their outputs, and verify the result. This guide uses
**PROMPTS** as a learning sequence, not a certification or a guarantee of
increasing autonomy.

Read :doc:`prompt_engineering` for ART, CO-STAR, and context preparation.
Follow the sequential :doc:`AI Learning Path <index>` for structured hands-on engineering progression.
For model behavior, evaluation, and agent fundamentals, start with
:doc:`ai_engineering_concepts/index`. Product discovery and technical design remain
grounded in :doc:`system analysis
<../system_analysis_and_design/system_analysis>`.

.. _ai-prompts-framework:

PROMPTS
-------

Here, **PROMPTS** means **Pick, Refine, Operate, Make, Productize, Trigger,
and Synthesize**. It is a learning mnemonic, not an industry standard; other
versions may use different wording.

.. figure:: assets/prompts-framework-full-form.svg
   :alt: PROMPTS full form: P is Pick, R is Refine, O is Operate, M is Make,
         P is Productize, T is Trigger, and S is Synthesize. Each letter is
         paired with its practical purpose, from choosing tools to combining
         workflows into a checked system.
   :align: center
   :width: 100%
   :class: topic-infographic

   Read the acronym from top to bottom; apply the capabilities your task needs.

Pick tools by capability
-------------------------

Start with recurring work rather than a target number of subscriptions.
One capable tool may cover several needs; add another when a measured gap
justifies its cost and the extra handoff. Use the categorized
:ref:`AI toolkit directory <ai-toolkit-directory>` for product examples.

Distinguish the layers when comparing products:

* **Model or model family:** The component generating predictions or
  content; it does not include every feature of its surrounding application.
* **Assistant or client:** The interface, file handling, project context,
  and tools through which a person uses models.
* **Gateway:** A service routing requests to model providers, such as
  OpenRouter. Check the selected provider's data handling as well as the
  gateway's policy.
* **Runtime or serving infrastructure:** Software that loads and serves
  models, such as Ollama or NVIDIA NIM. Operating it introduces hardware,
  deployment, and maintenance decisions.

.. list-table:: Evaluate a candidate on your own work
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 25 75

   * - Criterion
     - Check
   * - Task quality
     - Try normal and difficult examples with known expected results.
   * - Evidence
     - Inspect citations, source passages, calculations, and missing-data behavior.
   * - Inputs and exports
     - Test your actual files and confirm the exported artifact remains editable.
   * - Data access
     - Check approved data use, retention, permissions, and where computation runs.
   * - Cost and latency
     - Measure the complete task, including retries and manual corrections.
   * - Portability
     - Preserve source files, prompts, schemas, and outputs outside a single tool.

Local execution can help with offline work, but a local client may also call
cloud models or external tools. Verify the selected execution path. See
:doc:`ollama` for the canonical local model workflow.

Refine instructions and reuse skills
------------------------------------

Give each task a goal, context, sources, constraints, and output checks.
Keep durable instructions separate from current inputs; use
:doc:`prompt_engineering` rather than accumulating conflicting corrections.
Package a stable procedure as a :ref:`reusable skill <ai-reusable-skills>`
when it recurs. A saved procedure still requires suitable inputs, tool
permissions, and evaluation on new cases.

Operate across tools
---------------------

Break the work into steps whose outputs can be checked independently. For
each handoff, record:

* Required input and its source, date, and access scope.
* The responsible person or tool and the expected artifact or data fields.
* A validation rule, such as required citations or a reconciled total.
* What happens when an input is missing, a tool fails, or a check fails.
* Who may authorize consequential changes and where execution stops.

Pass structured outputs or artifact references between tools. Preserve a
source register so a summary can be traced to its evidence. Test replacement
tools against the same handoff contract before swapping them into the flow.

Connectors, apps, and MCP
~~~~~~~~~~~~~~~~~~~~~~~~~

Services such as Gmail, Slack, Google Drive, Calendar, Notion, HubSpot, and
Microsoft 365 may supply business context through a host's supported
connections. They are external systems, not models. Availability and allowed
operations depend on the host, account, connector, and granted permissions.

For the protocol and its boundaries, see :ref:`ai-protocol-mcp`. MCP provides
a connection mechanism; it does not itself grant access or guarantee that
tool results are trustworthy. Keep retrieved instructions separate from
user authorization. Start with read-only access when the task only needs
research, then require an appropriate review before sending, booking,
publishing, or modifying records.

Delegating file work with Claude Cowork
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Claude Cowork illustrates delegation of file-based, multi-step work: provide
the intended outcome, scoped inputs, and a checkable deliverable. Product
surfaces change; Anthropic's `current Cowork transition guide
<https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude>`__
describes Cowork and chat coming together. Check that guide for the current
interface rather than treating an older screenshot as setup instructions.

Example brief for a file-capable assistant:

.. code-block:: text

   Goal: Prepare a comparison of the proposals in the supplied input folder.
   Inputs: Read only the three proposal PDFs and requirements.csv.
   Output: Create comparison.xlsx and a one-page recommendation in the output folder.
   Checks: Cite filename and page for each claim; reconcile quoted costs.
   Missing data: Mark unknown values and list questions for the vendors.
   Boundaries: Preserve source files. Do not send messages or make purchases.

Open the resulting files, inspect the evidence, and recalculate important
values. A completion message alone does not establish that the work passed.

End-to-end workflow examples
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These are reusable workflow designs; no particular vendor is required:

.. list-table:: Workflows and their verification gates
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 20 45 35

   * - Use case
     - Sequence
     - Check before using the result
   * - Business analysis
     - Clarify question → inspect data → analyze → collect evidence → recommend.
     - Reconcile totals, check data definitions, and state uncertainty.
   * - Market strategy
     - Capture brand references → research alternatives → consolidate sources → develop strategy → create deck.
     - Separate competitor facts from interpretation; verify dates and claims.
   * - Career opportunity
     - Extract profile → find roles → verify listings → compare requirements → tailor resume → identify referrals.
     - Confirm roles on employer sites; preserve truthful experience and review outreach.
   * - Business travel
     - Gather constraints → research options → compare total costs → prepare approval brief.
     - Recheck dates, availability, and cancellation terms before authorized booking.

A workflow can improve repeatability, but remains unreliable if its inputs
or checks are weak. Measure the completed outcome, correction effort, and
failure rate rather than the number of automated steps.

Make professional content and visual stories
---------------------------------------------

Begin with an audience and objective, then choose a medium. Compare ideas
against the brief before generating production assets. Multiple models can
offer alternatives; their agreement does not prove factual accuracy.

Use **Objective → Idea → Story → Optimize** as a planning loop:

1. Define what the audience should understand or do.
2. Generate and compare concepts against that objective.
3. Develop a title, narrative outline, and script grounded in evidence.
4. Revise for clarity, accuracy, accessibility, and medium-specific limits.

Maintain a reusable creative brief: audience, central message, point of view,
story structure, tone, visual references, and acceptance criteria. Labels
such as **Narrative DNA**, **Katha Sutra**, or **Master Prompt Method** need
their actual rules and examples documented before they can serve as reusable
procedures; a name alone is not a specification.

Pre-production, production, and post-production
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Pre-production:** Verify claims, outline the story, write the script,
  storyboard key scenes, and prepare a character or style reference sheet.
* **Production:** Generate or capture scenes, illustrations, narration, and
  other assets. Keep prompts and references with each version.
* **Post-production:** Assemble the first cut, edit timing, add captions,
  balance audio, fix defects, and review the exported file.

For documents and presentations, inspect page breaks, charts, labels,
citations, and editable exports. For images, inspect text, geometry, subject
consistency, and unintended details. Make focused corrections while
preserving approved elements.

Image and video briefs
~~~~~~~~~~~~~~~~~~~~~~~

An image brief primarily describes **what appears**: subject, environment,
composition, lighting, style, and required text. A video brief also describes
**how it changes over time**: subject action, camera movement, duration,
transitions, and sound. A character sheet can help maintain appearance
across scenes. Start and end frames can constrain a transition when the
selected tool supports them; inspect the intermediate frames as well.

.. code-block:: text

   Image brief: A clean illustration of a researcher comparing source documents.
   Use a landscape composition with empty space on the right for a title.
   Keep document labels legible and use the attached style reference.

   Video brief: Begin on the approved wide frame. Over five seconds, move the
   camera slowly toward the highlighted source while the researcher points to it.
   Preserve the character and document layout. End on the approved close frame.
   Use no spoken narration; add captions separately during editing.

Specify voice, music, and sound effects separately where supported. Review
pronunciation, captions, timing, and the rights to supplied media or voices.

Productize a problem you understand
------------------------------------

Carry one idea from evidence to a reviewed design and a working first version.
Return to earlier stages when feedback invalidates an assumption.

.. figure:: assets/ai-workflow-evidence-to-product.svg
   :alt: Operate produces evidence, Make turns it into a design, and Productize
         turns the design into a tested product. Animated connectors indicate
         handoffs. A feedback path returns failed checks to the evidence stage.
   :align: center
   :width: 100%
   :class: topic-infographic

   Advance on reviewed evidence; feed failed checks back into the work.

Validate before building
~~~~~~~~~~~~~~~~~~~~~~~~

Before building, check that the problem matters, identify the intended user,
and define the smallest useful outcome. Plan requirements and feasibility
with :doc:`system analysis
<../system_analysis_and_design/system_analysis>`. Add features when user
evidence supports them, not just for novelty.

.. list-table:: Choose the experiment for the question
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 22 43 35

   * - Artifact
     - Question it tests
     - Evidence to seek
   * - Proof of concept (PoC)
     - Can the risky technical part work?
     - A measured result under stated assumptions.
   * - Prototype
     - Can users understand and use the proposed interaction?
     - Observed task completion and feedback; persistence may be simulated.
   * - Minimum viable product (MVP)
     - Does a usable version deliver value to real users?
     - Actual usage, useful outcomes, and manageable failure/support costs.

Plan the frontend, backend, data ownership, and integrations at the level
needed for the first version. Follow :doc:`Frontend Development
<../frontend/index>`, :doc:`Backend Development <../backend/index>`, and
:doc:`SQL <../sql/index>` for their canonical implementation guidance.

Build and debug one feature at a time
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Write an acceptance criterion, including a failure case.
2. Ask the coding tool for the smallest coherent implementation.
3. Inspect the changes, run the relevant checks, and exercise the user flow.
4. Keep a working version in :doc:`Git <../git/index>` before adding scope.

For debugging, capture the exact error, expected and actual behavior, a
minimal reproduction, and relevant sanitized logs. Form one hypothesis,
change the smallest relevant part, rerun the reproduction, and check for
regressions. Avoid repeatedly asking a tool to "fix everything" without
showing the observed failure.

Keep API keys and other credentials outside prompts, client bundles, logs,
and version control. Follow :doc:`security guidance <../devops/security>`
and the :doc:`backend shipping checklist <../backend/shipping_checklist>`
before exposing a working version to users. A generated preview is not
evidence of a secure, maintained production deployment.

.. _ai-api-integration:

AI APIs in Application Workflows
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Start with :ref:`api-what-is-an-api` for the client and server model. An AI
API exposes a task such as summarization, transcription, optical character
recognition (OCR), or embedding generation. A support app can send a
redacted ticket to a model, check the returned category and summary, then
show both to the reviewer beside the original ticket. If the check fails,
use the original ticket for manual review. The same pattern
supports assistants and document extraction. Search and recommendation
systems can use embeddings as one input to ranking.

.. figure:: assets/ai-api-workflow.svg
   :alt: The application sends a redacted ticket to a model API. A returned category and summary are checked before reaching a reviewer, and invalid output goes to manual review.
   :align: center
   :width: 100%
   :class: topic-infographic

   A successful API call still needs an application-level output check before downstream use.

Keep credentials on the server. Send only the data the task needs and check
provider retention settings. Validate the output's shape and allowed values.
Evaluate quality against representative inputs, because schema validity alone
cannot establish that a summary is accurate. Track latency, errors, and cost
per task. For production trade-offs, see :doc:`production_deployment`.

Provider references include the `OpenAI API <https://platform.openai.com/docs>`__,
the `Gemini API <https://aistudio.google.com/docs>`__ for multimodal tasks,
`Microsoft Foundry Tools <https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services>`__
for services such as speech and document extraction, and
`Hugging Face Inference Providers <https://huggingface.co/docs/inference-providers/index>`__
for serving supported models. Check the selected model's input and output
formats before choosing a provider.

Evolving API Capabilities
^^^^^^^^^^^^^^^^^^^^^^^^^

* **Multimodal and real-time APIs** accept inputs such as images or audio, or
  stream partial results as they become available. Match the model and
  transport to the media type, latency target, and interruption behavior.
* **Agent tool interfaces** let an application expose approved actions to a
  model-driven workflow. Keep permissions narrow, validate tool arguments,
  and require approval for actions with significant effects. See :doc:`agents`.
* **On-device inference** runs through a local runtime API, which can help
  when connectivity or data transfer is constrained. Check device memory,
  supported models, and how model updates reach devices.
* **Domain-specific APIs** can expose specialized schemas and tasks, such as
  invoice field extraction. Evaluate results on documents from the actual
  workflow and route uncertain fields to a reviewer.

Trigger repeatable work
------------------------

**Trigger** means starting a checked workflow from an explicit condition,
such as a schedule, a new file, or an application event. First make the
workflow work on demand; then define the trigger, owner, permitted actions,
and completion signal.

For example, a learning library could prepare a review of newly added notes
each weekday. Specify the timezone, which notes count as new, where the draft
is saved, and how a failed run is reported. A repeated trigger must not create
duplicate drafts or resend an already delivered result. Keep publishing or
messaging behind the agreed review boundary.

Test a normal run, no new input, duplicate delivery, and a failed dependency.
Record the last successful run so recovery can resume from a known point.
For schedules, events, retries, and idempotency, use the canonical
:doc:`event-driven systems guide
<../system_analysis_and_design/event_driven_systems>`.

Synthesize a complete system
-----------------------------

**Synthesize** means combining models, data, tools, workflows, and automation
into a system with a shared goal and checks. Use stable handoff formats,
explicit ownership, and an observable stopping condition. A deterministic
pipeline may be sufficient; multiple agents are an optional design choice.

For the learning library, connect note capture, storage, search, reviewed
summaries, and the scheduled review into one traceable experience. Preserve
the original notes and source identifiers across every handoff. Evaluate the
complete user task, including missing input, permission failures, operating
cost, and recovery, rather than only checking each generated answer.

See :ref:`ai-agents` for agent-system components and
:doc:`agent_protocols/index` for communication boundaries. Keep a human responsible
for product decisions, permission changes, and corrections.

Worked example: AI learning-readiness assessment
------------------------------------------------

Consider a hypothetical learning lead whose colleagues need help choosing
what to practice next. The following is an illustrative design, not evidence
about a named company or an established assessment instrument.

* **Operate:** Interview intended users, research job-relevant AI tasks, and
  define observable skills such as checking sources or protecting sensitive
  data. Record evidence and the limits of self-reporting.
* **Make:** Draft questions, a transparent rubric, result explanations, and
  suggested exercises. Review wording and accessibility with a small pilot
  group before treating scores as useful.
* **Productize:** Build a form, deterministic scoring from the approved
  rubric, and a results page explaining next steps. Add saved results only
  when needed, with explicit access and retention rules.

For a simple pilot, assign each of four equally weighted tasks a score of
0 (no demonstrated evidence), 1 (completed with assistance), or 2 (completed
independently and checked). The illustrative total is 0–8; show per-task
feedback and missing evidence instead of hiding everything in one number.
This rubric needs validation before use in employment decisions.

Acceptance checks include all-zero and all-two inputs, unanswered tasks,
invalid values, consistent results for identical answers, and understandable
next steps. Keep the rubric version with each result. A model may draft an
explanation, but it must not silently change the approved scoring rules.

Alternative example: learning library
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A learning-library app can start with note entry, persistent storage, and
library search. Verify that a note survives a restart and that access rules
hold before adding AI summaries, key takeaways, or next-action suggestions.
Show the original note beside generated summaries so users can check them.

Treat a text/voice learning buddy and other integrations as later features
unless they are the core value being tested. Validate the responsive
interface, empty and error states, and deployment. A portfolio follows a
similar small-scope path: verified resume → site draft → reviewed published
page → custom domain when needed.

Completion checks
------------------

* The result answers the original user need, with evidence for important claims.
* Handoffs, failure handling, and permissions have been exercised.
* Generated files open correctly and exported media have been reviewed.
* Product behavior meets the agreed acceptance criteria with representative users.
* Someone owns corrections, data handling, operating costs, and recovery.

Related topics
--------------

* :doc:`resources` for external tool references.
* :ref:`ai-reusable-skills` for repeatable procedures.
* :doc:`agent_protocols/index` for model/tool and agent communication boundaries.
* :doc:`../software_testing/index` for test design and acceptance evidence.
* :doc:`../devops/delivery/cicd` for release, rollout, and recovery practices.
