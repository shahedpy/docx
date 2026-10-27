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

Use fine-tuning when:

- The task is stable and repeated.
- You have enough high-quality examples.
- The model must consistently follow a specific style or format.
- Prompting alone cannot reliably produce the desired behavior.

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
one-off prompts. The term is platform-dependent: a skill is not a capability
learned automatically by the model, and it is not a universal AI protocol.

MCP and skills solve different problems. MCP standardizes access to external
tools and data, while a skill describes how an agent should perform a type of
work. A skill may use one or more MCP tools.

.. _ai-agents:

AI Agents
---------

An AI agent is a system that uses a model, tools, memory, and control logic to
work toward a goal with some degree of autonomy.

Common agent loop:

1. Perceive the current request, environment, or available data.
2. Decide what to do next using the model and current context.
3. Act through tools, APIs, code execution, or other systems.
4. Store useful results, state, or feedback.
5. Continue until the goal is complete or a stopping condition is reached.

Common capabilities include task automation, web or data retrieval, API
integration, multi-step planning, analysis, and long-running workflows.

Good agent design should define clear goals, permissions, success criteria,
tool boundaries, error handling, and human approval points for sensitive
actions.

For the communication protocols that standardize agent interfaces (including
AG-UI, Function Calling, MCP, and Agent2Agent), see :doc:`agent_protocols`.
