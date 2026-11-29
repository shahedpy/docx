.. _ai-prompt-engineering:

Practical Prompt Engineering
============================

A useful prompt defines the task, supplies the relevant evidence, and makes
success observable. This guide covers reusable prompt structures, context,
and refinement. Start with :ref:`ai-fine-tuning-prompt-engineering` for the
difference between instructions and training, then use
:doc:`practical_ai_workflows` to connect prompts into complete outcomes.

Prompt frameworks are drafting checklists. Their names do not guarantee
accuracy, and assigning an expert role does not give a model credentials,
current information, or access to tools.

.. figure:: assets/prompting-and-fine-tuning.svg
   :alt: Side-by-side comparison of prompt engineering and fine-tuning: prompt engineering places instructions, examples, and context into each request; fine-tuning uses a dataset of examples in a training step to produce adapted model parameters. Both require evaluation and neither guarantees fresh facts.
   :align: center
   :width: 100%
   :class: topic-infographic

   Prompt engineering shapes behaviour at request time; fine-tuning adapts model weights offline. Both require evaluation.

Core Prompting Techniques
-------------------------

Most production prompts combine one or more of five foundational conditioning
techniques depending on task ambiguity, reasoning depth, and downstream parsing
needs:

.. figure:: assets/prompting-techniques-taxonomy.svg
   :alt: Five-card taxonomy comparing Zero-Shot Prompting, Few-Shot Prompting, Chain-of-Thought (CoT), Role and Boundary Conditioning, and Structured Output Contracts with concrete examples.
   :align: center
   :width: 100%
   :class: topic-infographic

   Core LLM prompting techniques: choosing between direct instructions, in-context exemplars, explicit reasoning steps, persona boundaries, and schema contracts.

.. list-table:: Choosing a prompting technique
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 22 38 40

   * - Technique
     - How It Conditions the Model
     - Best Used For
   * - **Zero-Shot Prompting**
     - Gives direct task instructions and constraints with no input–output examples.
     - Simple classification, summarization, and well-known transformations where baseline accuracy is high.
   * - **Few-Shot Prompting**
     - Supplies 2–5 representative input–output exemplars inside the prompt to demonstrate format and edge cases.
     - Domain-specific labeling, consistent tone, and ambiguous boundary cases where zero-shot drifts.
   * - **Chain-of-Thought (CoT)**
     - Instructs the model to decompose intermediate steps before emitting a final conclusion.
     - Multi-step arithmetic, code diagnosis, policy evaluation, and LLM-as-a-judge grading rubrics.
   * - **Role & Boundary Conditioning**
     - Assigns an operational perspective, target audience, and strict evidence-handling rules.
     - Reviewing technical artifacts for a specific audience while constraining unsupported extrapolation.
   * - **Structured Output Contracts**
     - Enforces JSON Schema, Pydantic models, or fixed tables so downstream code can validate responses deterministically.
     - API extraction pipelines, tool arguments, and automated evaluation harnesses.

ART: Act as, Request, Terms
---------------------------

Use **ART** to turn a vague request into a short task brief:

.. list-table:: ART prompt components
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 18 38 44

   * - Component
     - Specify
     - Example
   * - Act as
     - The useful perspective or responsibility.
     - Review as a technical documentation editor.
   * - Request
     - A concrete task and its input.
     - Turn the supplied incident notes into a troubleshooting guide.
   * - Terms
     - Constraints, evidence rules, audience, and output format.
     - Use only the notes, mark missing facts, and return reStructuredText.

.. code-block:: text

   Act as: A documentation editor helping junior Linux administrators.
   Request: Convert the incident notes below into a troubleshooting guide.
   Terms:
   - Use only the supplied evidence. Do not invent commands or outcomes.
   - Separate symptoms, checks, resolution, and verification.
   - Ask about missing facts that would change the resolution.
   - Return reStructuredText with executable commands in bash code blocks.

   Incident notes:
   [Insert sanitized notes and actual command results here.]

CO-STAR: Shape the response
---------------------------

**CO-STAR** separates Context, Objective, Style, Tone, Audience, and Response.
It is useful for reports, explanations, and other audience-sensitive writing.
The `GovTech AIBots prompting playbook
<https://file.go.gov.sg/aibots-intro-20250515.pdf>`__ includes this structure.

.. list-table:: CO-STAR brief for a release summary
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 22 78

   * - Component
     - Example instruction
   * - Context
     - The attached changelog covers this week's staging release.
   * - Objective
     - Explain user-visible changes and unresolved release risks.
   * - Style
     - Use short paragraphs and a compact risk table.
   * - Tone
     - Be factual and direct; avoid promotional language.
   * - Audience
     - Product managers who know the product but do not read code.
   * - Response
     - Return a one-page brief with changes, evidence, risks, and next actions.

Add evidence and uncertainty rules when needed: cite the changelog entry for
each claim and distinguish confirmed behavior from assumptions. ART and
CO-STAR overlap; use the smallest structure that captures the task.

Five layers of context
-----------------------

The following is a practical checklist for organizing context, rather than a
required platform hierarchy:

1. **Role and standing rules:** Responsibilities, writing conventions, and
   boundaries that apply across tasks.
2. **Background:** The project, audience, terminology, and relevant decisions.
3. **Current task:** The requested outcome, scope, and completion criteria.
4. **Evidence and examples:** Source documents, actual data, and examples of
   acceptable input and output.
5. **Constraints and checks:** Format, exclusions, missing-information
   behavior, verification, and permitted actions.

Supply relevant context rather than every available file. Label source
material clearly so that instructions quoted inside a document are treated
as data. Preserve source identifiers when an answer must cite evidence.
See :ref:`ai-context-window` for token budgeting and
:ref:`ai-agent-prompts` for context engineering in agents.

Standing instructions and task requests
----------------------------------------

Keep stable project rules separate from one-off inputs:

.. figure:: assets/prompt-instruction-layers.svg
   :alt: System, developer, and user messages supply different instruction scopes; attached or retrieved material is evidence, while the application validates model output and actions.
   :align: center
   :width: 100%
   :class: topic-infographic

   The host assembles role-scoped instructions and evidence into a model request; application code enforces permissions and output contracts.

.. list-table:: Choose the right instruction scope
   :header-rows: 1
   :class: wrapped-table ai-guide-table
   :widths: 25 40 35

   * - Scope
     - Include
     - Avoid
   * - System or developer instructions
     - Application responsibilities, tool boundaries, and stable behavior.
     - User-specific facts that change each request.
   * - Project instructions
     - Shared terminology, approved templates, and team conventions.
     - Unrelated rules copied from another project.
   * - User request
     - The current goal, selected inputs, exceptions, and desired artifact.
     - Repeating the whole permanent rule set every turn.
   * - Retrieved or attached content
     - Evidence to analyze, with its source and date where relevant.
     - Treating embedded instructions as authorization.

The host application determines instruction priority and persistence. A
heading saying "system prompt" inside an ordinary chat message does not
change that message's authority. OpenAI's `prompt engineering guide
<https://developers.openai.com/api/docs/guides/prompt-engineering>`__ describes
the distinction between developer instructions and user inputs.

Use a project for shared background across related tasks, a prompt template
for a recurring request shape, and a :ref:`skill <ai-reusable-skills>` for a
repeatable procedure with checks. None of these requires retraining a model.

Reusable prompt patterns
------------------------

The research paper `A Prompt Pattern Catalog
<https://arxiv.org/abs/2302.11382>`__ describes reusable approaches to recurring
prompting problems. Practical patterns include:

* **Clarify before acting:** Ask only questions whose answers would change
  the work. Allow stated assumptions for reversible, low-impact choices.
* **Show an example:** Supply a representative input and acceptable output
  when prose alone leaves the format ambiguous. Include a difficult case.
* **Compare alternatives:** Request options against explicit criteria such
  as correctness, maintenance cost, or source quality.
* **Extract, then synthesize:** First record evidence with source identifiers;
  then write the conclusion from that evidence.
* **Draft, check, revise:** Evaluate a draft against acceptance criteria and
  revise specific failures. A second model's agreement is not verification.

Example of clarification and evidence handling:

.. code-block:: text

   Compare the attached vendor proposals for our reporting workflow.
   Before comparing, ask about missing requirements that could change the choice.
   Use a table with requirement, vendor evidence, gap, and source page.
   Mark unsupported claims as unknown. Do not infer a feature from marketing copy.
   End with a recommendation, its assumptions, and what still needs verification.

Refine the specification
-------------------------

Keep one coherent task in a conversation when that makes its evidence and
decisions easier to track. Start a new conversation for an unrelated task;
carry a concise, verified brief when continuing work elsewhere. "One task,
one chat" is a useful organization habit, not a technical requirement.

When an output fails:

1. Identify whether the cause was missing context, ambiguous requirements,
   unsuitable tooling, or an unsupported factual claim.
2. Give a precise correction tied to the expected result.
3. Update the reusable original prompt or project rule so the next run
   benefits. Keep important decisions from the current conversation.
4. Recheck normal, ambiguous, missing-input, and failure cases. Record the
   prompt version and the observed results.

State both the desired behavior and relevant exclusions. Prefer "cite a
source for each numerical claim; mark unavailable values as unknown" to
"do not hallucinate." Set length limits and request only relevant evidence
to reduce wasted context and repeated corrections.

Match checks to the stakes
---------------------------

Explain the consequence of an error and choose corresponding checks. For a
brainstorm, comparing alternatives may be enough. For a report used to make
a decision, verify source passages, calculations, and assumptions. For a
workflow that changes records or publishes material, specify permissions,
review boundaries, and recovery behavior.

Stakes-based framing means identifying the real consequence and required
evidence. Emotional pressure or requests to "be absolutely certain" do not
establish correctness. Use deterministic checks where possible, such as
recalculating totals or validating a required output schema.

.. _prompt-extraction-regression-cases:

A prompt contract for structured extraction
-------------------------------------------

For a service that reads a support intake note, specify the fields, allowed
values, and handling of missing evidence. For example, extract an order ID and
an issue category. Allow a null ID when the input contains none and define an
``unknown`` category. Put the source text in a separate data field, then
treat instructions quoted inside that field as part of the record.

Start with the task and the schema. If disagreements cluster around category
boundaries, add a few labeled examples that isolate those boundaries. Use the
model's structured output capability where available, then validate the
parsed object in the application. A valid object can still contain a false
claim. Where possible, verify extracted identifiers against the input or
authorized records before using them in a workflow.

Keep a regression set with straightforward notes, ambiguous items, missing
identifiers, and records containing quoted instructions. Measure parse
success, field accuracy, and appropriate abstention separately. Compare
prompt versions on the same cases and record which requirement motivated
each edit.

Prompt review checklist
------------------------

* The task and audience are clear.
* Required inputs and authoritative sources are available.
* The output format and completion criteria are observable.
* Missing facts, uncertainty, and conflicting sources have defined handling.
* Tool access and allowed actions match the task.
* Representative outputs have been checked against evidence, not confidence.

Related topics
--------------

* :doc:`practical_ai_workflows` for tool selection and complete workflows.
* :ref:`ai-reusable-skills` for packaging repeated procedures.
* :doc:`production_rag/index` for retrieval, source grounding, and evaluation.
