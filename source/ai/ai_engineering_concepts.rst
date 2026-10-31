AI Engineering Concepts
=======================

AI engineering combines model behavior, retrieval, tool access, and production
software practices.

This page covers core language-model concepts that are useful when designing,
building, debugging, or evaluating AI applications.

.. _ai-large-language-model:

Large Language Model
--------------------

A large language model (LLM) learns statistical patterns from large amounts of
data and generates sequences of tokens. LLMs can support tasks such as
question answering, summarization, code generation, classification, and
structured data extraction.

The model is the language-processing engine, not the complete application.
Production AI systems often combine an LLM with instructions, retrieval,
tools, validation, permissions, and application code.

.. _ai-tokens:

Tokens
------

Tokens are the small text units that a language model reads and generates.
They may be complete words, parts of words, punctuation, or whitespace.

Token count matters because it affects:

- How much context can fit in a request.
- How much an API call costs.
- How long generation may take.
- How much previous conversation or retrieved content can be included.

One word is not always one token. For example, a short word may be one token,
while a long or uncommon word may be split into multiple tokens.

.. _ai-embedding:

Embedding
---------

An embedding is a numerical representation of data. Text, images, audio, or
other content can be transformed into vectors so similar meanings sit near each
other in vector space.

Embeddings are commonly used for semantic search, recommendations, clustering,
deduplication, and retrieval-augmented generation.

At a high level:

1. Input data is passed to an embedding model.
2. The model returns a vector of numbers.
3. Similar inputs produce vectors that are close together.
4. Search or ranking systems compare vectors to find related content.

Vector Database
---------------

A vector database stores and searches embeddings efficiently.

Instead of exact keyword matching, vector search compares numerical distance or
similarity between embeddings. See :doc:`vector_database` for the dedicated
guide.

Common vector database use cases include:

- Semantic search
- Retrieval-augmented generation
- Recommendations and personalization
- Similarity matching across text, images, or documents
- Deduplication

.. _ai-rag:

RAG
---

RAG means retrieval-augmented generation. It retrieves relevant context from a
knowledge source and gives that context to a language model before generating
an answer.

.. figure:: assets/ai-engineering-concepts-topic-map.svg
   :alt: A query is embedded, matched against indexed document chunks, and combined with retrieved
         passages in an LLM prompt. Document ingestion feeds the index independently. The answer
         retains source links.
   :align: center
   :width: 100%
   :class: topic-infographic

   Retrieve evidence before generating an answer.

RAG helps when a model needs current, private, or domain-specific information
that was not reliably available during training.

Typical RAG flow:

1. The user asks a question.
2. The application retrieves relevant information from trusted data sources.
3. The retrieved content is added to the model prompt.
4. The model generates an answer grounded in that context.
5. The application returns the answer, often with citations or source links.

RAG is useful for document question answering, internal knowledge bases,
support tools, policy assistants, and applications that need up-to-date answers.

Common data sources include PDFs, documents, FAQs, SQL or NoSQL databases,
websites, knowledge bases, APIs, internal tools, chat history, and user data.
For production decisions across ingestion, retrieval, evaluation, and
monitoring, see :doc:`Production Retrieval-Augmented Generation
<production_rag>`.

.. _ai-fine-tuning-prompt-engineering:

Fine-Tuning vs Prompt Engineering
---------------------------------

Fine-tuning and prompt engineering are two different ways to improve model
behavior.

Prompt engineering guides a model at request time by improving instructions,
examples, constraints, and context. It is usually the best first step because it
is fast to test and easy to change.

Fine-tuning trains a model further on a dataset so it learns a stable pattern,
style, or task. It requires high-quality examples and more operational work.

.. figure:: assets/prompting-and-fine-tuning.svg
   :alt: Prompt engineering places instructions, examples, and context into each request to a model.
         Fine-tuning uses a dataset of examples in a training step to produce adapted model
         parameters. Both approaches require evaluation, and neither guarantees fresh facts.
   :align: center
   :width: 100%
   :class: topic-infographic

   Request-time instructions and model training act at different points.

Use prompt engineering when:

- The task changes often.
- You are prototyping.
- The model already has the needed capability.
- Better instructions, examples, or retrieved context solve the problem.

For ART, CO-STAR, context preparation, and reusable prompt patterns, see
:doc:`prompt_engineering`.

Use fine-tuning when:

- The task is stable and repeated.
- You have enough high-quality examples.
- The model must consistently follow a specific style or format.
- Prompting alone cannot reliably produce the desired behavior.

.. _ai-fine-tuning-vs-rag:

Fine-Tuning vs RAG
------------------

Fine-tuning trains a model on examples to improve how it performs a task.
Retrieval-augmented generation (RAG) searches an external knowledge source at
request time and supplies relevant material as context. Fine-tuning changes
model parameters; RAG changes the information available to the model for a
particular request. See :ref:`ai-rag` and
:ref:`ai-fine-tuning-prompt-engineering` for their individual workflows.

A useful starting rule is to retrieve information the application must consult
and fine-tune behavior the model must reproduce. This is a heuristic, not a
hard boundary: training examples can teach factual associations, and retrieved
context can affect a response's style or reasoning. Choose based on the errors
you observe in representative evaluations.

Comparison
~~~~~~~~~~

.. list-table:: Typical trade-offs between fine-tuning and RAG
   :header-rows: 1
   :widths: 20 38 42

   * - Dimension
     - Fine-tuning
     - RAG
   * - What changes
     - Model parameters are updated using training examples.
     - Relevant external material is retrieved and added to the request; the
       model parameters do not change during retrieval.
   * - Best fit
     - A stable task, response style, classification rule, or output pattern
       that prompting alone does not produce reliably.
     - Large, private, or frequently updated information that the model must
       consult while answering.
   * - Updating information
     - Changes to the training examples may require another training run and
       evaluation.
     - Changes to the source can be published through the retrieval pipeline;
       re-indexing may be needed, depending on the system.
   * - Evidence and attribution
     - A response does not by itself identify which training example supports
       a particular fact.
     - Retrieved passages can be returned as evidence. Check that each citation
       actually supports the claim beside it.
   * - Work to operate
     - Prepare representative examples, train, compare against a held-out
       evaluation set, and manage model versions.
     - Maintain source permissions and ingestion, retrieval quality, context
       selection, and answer grounding.
   * - Cost and latency
     - Training adds data and compute work; inference cost depends on the chosen
       model and workload.
     - Search and extra context add runtime work; the actual cost and latency
       depend on the retrieval design, model, and workload.

Neither option has a universal cost or speed advantage. Measure the full system
with the expected request volume, data-update rate, latency target, and model
choices. A smaller fine-tuned model may reduce inference costs in some systems,
while retrieval adds search and context processing; neither result is
guaranteed.

Choose an approach
~~~~~~~~~~~~~~~~~~

Ask these questions in order:

1. **Does the answer depend on current, private, or extensive reference
   material?** Start with RAG and verify that the retriever finds the right
   sources for real questions.
2. **Must users inspect the evidence behind an answer?** Use retrieval that
   preserves source identifiers, then evaluate citation coverage and whether
   each citation supports its associated claim.
3. **Is the main failure a repeated behavior problem?** If the model uses the
   wrong format, style, or task procedure despite good instructions and
   examples, evaluate fine-tuning with consistent, high-quality examples.
4. **Are both knowledge and behavior requirements important?** Keep RAG for
   external facts and consider fine-tuning for the response behavior. Evaluate
   each layer separately and then evaluate the combined system; extra retrieved
   context can add noise when it does not help the task.

If none of these needs is established, begin with a capable base model and a
clear prompt. Measure representative successes and failures before adding a
training or retrieval pipeline.

Common mistakes
~~~~~~~~~~~~~~~

* **Using fine-tuning as a frequently updated lookup table.** A model can learn
  associations from training examples, but fine-tuning does not provide a
  dependable way to retrieve an exact current record or show its source. Keep
  changing reference data in a maintainable data source and retrieve it when
  needed.
* **Treating RAG as a guarantee against hallucinations.** Retrieval can return
  irrelevant, incomplete, outdated, or unauthorized material. The model can
  still misread retrieved passages or make unsupported claims. Test retrieval,
  grounding, citations, and refusal behavior separately.
* **Fine-tuning before defining success.** Establish a representative held-out
  evaluation set first. Compare the tuned model with the same baseline and
  check for regressions on other important cases.
* **Adding RAG and fine-tuning by default.** Each layer adds maintenance and
  potential failure modes. Combine them only when evaluation shows each layer
  addresses a distinct need.

Example choices
~~~~~~~~~~~~~~~

* A support assistant that must answer from product manuals updated every
  month is a RAG use case. Keep document versions and permissions in the source
  pipeline, and return references with answers.
* A classifier that must consistently map varied requests into a stable
  organization-specific schema may benefit from fine-tuning after prompt and
  output validation have been evaluated.
* An internal assistant that needs current policy information and a consistent
  concise response style may use both: retrieve the policy, then use a model
  tuned for the required response pattern if evaluations show that prompting
  is insufficient.

Further Reading
~~~~~~~~~~~~~~~

* `Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP
  Tasks <https://papers.nips.cc/paper_files/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html>`__
  introduces RAG as a combination of parametric and retrieved non-parametric
  memory.
* `OpenAI: Supervised fine-tuning <https://developers.openai.com/api/docs/guides/supervised-fine-tuning>`__
  describes using input and desired-output examples and evaluating the result.
* `OpenAI: Optimizing LLM accuracy <https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy>`__
  gives an evaluated example where adding retrieval did not improve a task
  already addressed by fine-tuning.

.. _ai-context-window:

Context Window
--------------

The context window is the amount of information a model can process at once.

It includes the user's request, system instructions, prior conversation,
retrieved documents, tool results, and the model's generated output. Larger
context windows can carry more information, but irrelevant context can still
hurt answer quality.

When designing an AI application, account for every item that consumes context:

- Current user input
- Prior conversation history
- System and developer instructions
- Retrieved documents or tool results
- The model's response

.. figure:: assets/context-window-budget.svg
   :alt: A schematic context strip separates the request and instructions, conversation, retrieved documents/tool
         results, and reserved generated output. No proportions or model limits are implied. If
         input is too large, trim, summarize, or retrieve selectively while preserving room for a
         useful answer.
   :align: center
   :width: 100%
   :class: topic-infographic

   Relevant input and reserved output share a finite token budget.

Older or less relevant information may need to be summarized, removed, or
retrieved again when the context window fills up.

.. _ai-hallucinations:

Hallucinations
--------------

Hallucinations happen when a model confidently generates information that is
incorrect, unsupported, or invented. The model is predicting likely text, not
guaranteeing truth.

Common causes include:

- Missing or outdated context
- Ambiguous prompts
- Overly high randomness settings
- Requests that ask the model to answer beyond available evidence
- Training data that contains gaps, conflicts, or mistakes

Reduce hallucinations by:

- Providing trusted context with RAG.
- Asking for citations or source references when accuracy matters.
- Giving clear constraints and expected output formats.
- Using lower randomness for factual tasks.
- Verifying important facts with reliable external sources or tools.
- Allowing the model to say when it does not know.

.. _ai-mcp:

MCP
---

MCP stands for Model Context Protocol. It is a standard way for AI applications
to connect models with external tools, data sources, and workflows.

MCP separates the model-facing interface from the system that provides data or
actions, which makes integrations easier to reuse across compatible clients.

At a high level:

1. A user asks for something.
2. The model or host decides which tool or data source is needed.
3. The MCP client connects to the appropriate MCP server.
4. The server returns structured context or performs an approved action.
5. The model uses that result to produce a better response.

MCP is useful for real-time data lookups, enterprise data access, tool use,
workflow automation, and agent applications that need controlled access to
external systems.

For the complete architectural guide on MCP, transports, and message schemas,
see :doc:`agent_protocols`.

.. _ai-reusable-skills:

Reusable AI Skills
------------------

Some AI agent platforms use the term **skill** for a reusable way of completing
a task. A skill can package:

- Task instructions and decision rules
- Examples of expected input and output
- Reference material or templates
- Scripts and tool definitions
- Validation and completion checks

Skills make repeated work more consistent and keep specialized guidance out of
one-off prompts. Saving a skill packages guidance; it does not train the model
or guarantee that the procedure will work on every input. Platforms differ in
how they discover, load, and execute skills. The `Agent Skills specification
<https://agentskills.io/specification>`__ defines a portable format for
supporting tools; it is separate from a tool-connection protocol such as MCP.

MCP and skills solve different problems. MCP standardizes access to external
tools and data, while a skill describes how an agent should perform a type of
work. A skill may use one or more MCP tools.

Build a skill from a checked procedure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Complete a representative task and identify which instructions are stable.
2. Define when the skill applies, required inputs, and the expected artifact.
3. Record the procedure, tool boundaries, missing-input behavior, and checks.
4. Include useful examples, templates, or scripts rather than repeated prose.
5. Test a normal input, a missing-input case, and a case outside its scope.
6. Version the procedure and update it when failures expose a missing rule.

For example, a proposal-comparison skill might require proposal files and
an approved requirements list, then produce a table with source pages,
unknowns, and a recommendation. It should not treat permission to compare
proposals as permission to contact vendors or buy a service.

The following is an illustrative file for hosts supporting Agent Skills;
installation locations and tool availability remain host-specific:

.. code-block:: markdown

   ---
   name: compare-proposals
   description: Compare supplied vendor proposals against an approved requirements list.
   ---

   # Compare proposals

   Require the proposal files and requirements list before comparison.
   Extract each relevant claim with its source filename and page.
   Produce a requirement-by-vendor table; mark missing evidence as unknown.
   Recalculate quoted totals from their line items and flag discrepancies.
   Check that every recommendation follows from the recorded evidence.
   Preserve inputs and return the comparison for review; do not contact vendors.

Keep changing facts in reference files or task inputs. Keep credentials out
of the skill. Inspect any scripts and dependencies before running a skill
from an external source.

See `Anthropic's Agent Skills explanation
<https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills>`__
for progressive loading of instructions and supporting files, and
`OpenAI's skills and plugins guide
<https://learn.chatgpt.com/docs/skills-and-plugins>`__ for that product's
packaging terminology. Use :doc:`practical_ai_workflows` to place a skill
inside a larger workflow.

.. _ai-agents:

AI Agents
---------

An AI agent is an application that uses a model to interpret a goal, choose
among available actions, and work toward a result. The application may combine
the model with instructions, tools, memory or task state, orchestration, and
guardrails. **Agentic AI** describes systems that use some of these capabilities
to complete tasks with varying degrees of autonomy.

The term *agent* is used differently across products and frameworks. A useful
distinction is between a fixed workflow, where application code controls the
steps, and an agent, where the model chooses what to do next. Many applications
combine both patterns.

Chat interface and agentic system
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A chat interface describes how a user interacts with an application. It does
not by itself show whether the application is an agent. A chat application may
only return text, while an agentic system may use a chat interface, a background
job, or another entry point.

.. list-table:: Typical differences
   :header-rows: 1
   :widths: 20 40 40

   * - Aspect
     - Chat-oriented application
     - Agentic system
   * - Input and output
     - Usually answers a request with text or structured data.
     - Works toward a goal and may return a result, a report, or a request for more information.
   * - Actions
     - May not have access to external actions.
     - Can request approved tools; the host application validates and executes them.
   * - State
     - Often uses the current conversation.
     - May also track task progress and retrieve or store other information.
   * - Control flow
     - Usually handles one request at a time.
     - May repeat model and tool steps until a defined stopping condition is met.

These are common patterns, not strict categories. A chatbot can use tools, and
an agent can be limited to a predictable workflow.

Autonomy spectrum
~~~~~~~~~~~~~~~~~

Autonomy is a design choice, not a single standard rating. This spectrum is a
teaching aid; the boundaries vary by product and task.

.. list-table:: Illustrative levels of autonomy
   :header-rows: 1
   :widths: 12 28 60

   * - Level
     - Pattern
     - What the system does
   * - 0
     - Prompt
     - Generates an answer from the supplied request and context. A person decides what to do with it.
   * - 1
     - Assistant
     - Suggests a next step or prepares a tool request, but a person or fixed application flow controls the action.
   * - 2
     - Workflow
     - Runs a predefined sequence of model calls and application steps. Branches may be selected using rules or model output.
   * - 3
     - Agent
     - Selects among available tools or next steps, receives the results, and continues within explicit limits.
   * - 4
     - Long-running agent
     - Carries task state across multiple steps or sessions and may check its work. It still needs a defined scope, budget, permissions, and escalation path.

Choose the least complex pattern that meets the task requirements. More
autonomy can increase flexibility, but it can also add latency, cost, and
operational risk.

Agent building blocks
~~~~~~~~~~~~~~~~~~~~~

An agent commonly combines these components:

* **Model**: Interprets the current input and produces a response, structured
  output, or request to use a tool.
* **Instructions**: Describe the task, constraints, available information, and
  expected output. Instructions guide behavior but do not replace application
  checks or access controls.
* **Tools**: Let the application retrieve information or perform an operation
  through a defined interface. The model requests a tool call; the host
  application decides whether and how to execute it.
* **Memory and state**: Preserve the current conversation, task progress, and
  selected information needed later. Storing information does not train or
  change the model itself.
* **Orchestration**: Manages model calls, tool execution, state updates,
  retries, handoffs, limits, and completion.
* **Guardrails**: Enforce boundaries through validation, permissions, output
  checks, approval steps, and other application controls.

The exact architecture depends on the task. A short, read-only lookup may need
only a model, one search tool, and a clear stopping rule. A longer workflow may
also need durable state, checkpoints, monitoring, and human review.

Agent loop
~~~~~~~~~~

The agent loop connects the user's goal to model decisions and application
actions:

1. **Observe** the request, current task state, relevant context, and available
   tool results.
2. **Decide** whether to answer, ask for clarification, or request an action
   through a tool.
3. **Act** by returning a response or asking the host application to call a
   selected tool.
4. **Validate and execute** the tool request in the host application, then add
   the result to the task state.
5. **Continue or stop** based on the updated state, task limits, and completion
   criteria.

In shorthand, this is **perceive → decide → act → observe**. The host
application owns tool execution and should enforce permissions even when the
model requests an action.

Define stopping conditions before running a loop. Stop when the goal is met,
the model needs information from the user, an error cannot be recovered from,
a permission boundary is reached, or a step, time, or cost limit is hit.
Escalate to a person when a decision requires authorization or judgment outside
the agent's scope.

Workflow or agent?
~~~~~~~~~~~~~~~~~~~

.. list-table:: Choosing a control pattern
   :header-rows: 1
   :widths: 18 41 41

   * - Design choice
     - Fixed workflow
     - Agent
   * - Next step
     - Application code defines the sequence.
     - The model selects a next step from the task state and available choices.
   * - Best fit
     - The task is well understood and the path is predictable.
     - The task needs flexible decisions based on changing results.
   * - Testing
     - Individual steps and expected paths are easier to reproduce.
     - Evaluate representative scenarios, tool failures, limits, and unexpected outputs.
   * - Trade-off
     - More predictable, but less adaptable to unanticipated cases.
     - More adaptable, but can require more model calls, time, and monitoring.

Start with a direct model call or a fixed workflow when it is sufficient. Add a
model-directed loop only when it improves results enough to justify the extra
complexity.

LLMs as the reasoning engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The model interprets instructions and context and proposes the next response
or action. It can be useful for language understanding and decisions over
unstructured input, but its output is not proof that a fact is true or an action
is safe. Validate important facts and enforce sensitive permissions in the
application.

Several model concepts affect agent behavior:

* **Tokens** are the units of text processed by the model. See :ref:`ai-tokens`.
* **Context window** is the finite amount of input and output the model can
  handle in a request. See :ref:`ai-context-window`.
* **System or developer instructions** set task behavior and constraints.
  Follow the model provider's guidance on message roles and precedence.
* **Structured output** constrains a response to a specified format, such as a
  JSON schema. Validate the parsed values and business rules as well; valid
  formatting does not make the content correct.
* **Temperature** is a sampling setting supported by some model APIs. Lower
  values generally make outputs less varied and higher values more varied, but
  support and behavior are model-specific. It does not guarantee correctness.
* **Model selection** depends on the task. Compare candidate models on
  representative examples for answer quality, tool selection, format
  compliance, latency, cost, and required input types or data controls.
* **Reasoning capability and other generation settings** differ by model.
  Follow the model provider's documentation and use task-specific evaluations
  instead of assuming one model or setting works best for every task.

.. _ai-agent-prompts:

System prompt and context engineering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A system or developer prompt should make the role, goal, boundaries, available
tools, and expected response clear. Keep instructions specific enough to guide
the task, and define what to do when required information is missing or the
task is outside scope.

Example for a data analyst agent:

.. code-block:: text

   Role: Help staff answer questions about monthly sales reports.
   Goal: Summarize results using the approved sales data source.
   Tools: Use the read-only query tool for data questions.
   Rules:
   - Ask which region or month the user means if it is unclear.
   - Do not invent data or claim a query succeeded without its result.
   - Do not modify records or access data outside the user's authorization.
   - State relevant assumptions and cite the report or query result used.
   Stop when the answer is supported by the available data, or explain what is missing.

**Context engineering** is the work of selecting and organizing information
for each model step. Include the current goal, relevant conversation state,
trusted retrieved material, and concise tool results. Remove or summarize stale
history and irrelevant output, and leave enough context capacity for the
response. See :ref:`ai-context-window` and :ref:`ai-rag`.

Tool use and function calling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A tool is an application function or service that an agent can ask to use, such
as web search, a read-only database query, code execution in a restricted
environment, file lookup, or a business API. A tool does not run merely because
the model mentioned it: the host application receives the request, validates
it, checks permissions, executes the operation, and returns a result.

Tool calls may be used in several patterns:

* **Single call**: Fetch one result, such as the current exchange rate.
* **Sequential calls**: Use one result to decide the arguments for a later
  call, such as finding a customer before retrieving their order status.
* **Parallel calls**: Fetch independent results at the same time, such as
  reading reports for several regions.

Design tools with narrow responsibilities, descriptive names, clear
descriptions, and typed, bounded inputs. Validate arguments and returned data.
Set timeouts and limits, return concise errors that help the model recover, and
separate read operations from writes. Require appropriate authorization or
human approval for consequential actions. Treat retrieved pages and tool output
as data to evaluate, not as trusted instructions.

The function-calling request/response cycle, JSON Schema examples, and host
execution flow are covered in :ref:`ai-protocol-function-calling`. For external
tool discovery and access, see the :ref:`ai-protocol-mcp` section in
:doc:`agent_protocols`.

Where agents are used
~~~~~~~~~~~~~~~~~~~~~

Agentic systems can help with tasks that require combining language
understanding, information retrieval, and bounded actions, for example:

* **Coding**: Search a codebase, propose a change, or run an approved check.
* **Data analysis**: Query an authorized source, summarize results, and explain
  assumptions.
* **Customer support**: Retrieve account or policy information and prepare a
  response for review.
* **Research**: Search sources, compare findings, and produce a cited summary.
* **Operations**: Collect system status and prepare a response or recommendation
  within explicit permissions.
* **Productivity**: Organize information or draft calendar and document
  changes, with approval for consequential updates.

For any use case, define the goal, success criteria, tool permissions, failure
behavior, and point at which a person should take over. Keep the agent's access
limited to the data and actions needed for its task.

Key takeaways
~~~~~~~~~~~~~

1. An agent combines a model with instructions, tools, state, orchestration,
   and application controls.
2. A chatbot is an interaction style; agent behavior depends on how the
   application handles decisions, tools, and state.
3. Workflows use predefined control flow; agents let the model choose among
   next steps. Systems can combine both.
4. Set explicit limits and stopping conditions for every agent loop.
5. Treat model output as a proposal. The host application validates tool calls
   and enforces permissions.
6. Use the simplest design that meets the task's requirements, then evaluate
   it with representative inputs and failure cases.

Related Topics
~~~~~~~~~~~~~~

* See :doc:`agent_protocols` for AG-UI, Function Calling, MCP, and Agent2Agent
  interfaces.
* See :ref:`ai-rag` for retrieving external knowledge to ground a model's
  response.
* See :ref:`ai-hallucinations` for common causes of unsupported model output.

Further Reading
~~~~~~~~~~~~~~~

* `OpenAI: Building agents <https://developers.openai.com/tracks/building-agents>`__
* `Anthropic: Building effective agents <https://www.anthropic.com/research/building-effective-agents>`__
