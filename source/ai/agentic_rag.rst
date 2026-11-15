.. _ai-agentic-rag:

Agentic RAG
===========

Agentic retrieval-augmented generation (agentic RAG) lets an application
decide how to search, whether to refine a query, and when it has enough
evidence to answer. A fixed RAG pipeline performs a predefined retrieval
sequence; an agentic design adds model-guided decisions or tool calls.

Start with :doc:`Production RAG <production_rag/index>` for the retrieval basics and
deployment workflow. Agentic RAG is useful when a question needs multiple
searches or data sources. It adds model calls, latency, cost, and failure
modes, so use it only when a measured need justifies the extra control flow.

.. figure:: assets/agentic-rag-architecture.svg
   :alt: A controller plans searches across document, web, and service sources, checks the returned evidence, and drafts an answer with references.
   :align: center
   :width: 100%
   :class: topic-infographic

   A model can coordinate multiple retrieval steps and sources.

.. legacy-anchor:: how-it-works

Agentic Retrieval Workflow
--------------------------

An agentic retrieval workflow commonly:

1. Classifies the question and decides whether retrieval is needed.
2. Creates one or more focused search queries.
3. Routes queries to permitted sources, sometimes in parallel.
4. Checks the results for relevance, coverage, and conflicts.
5. Refines a search when needed, then answers with references to retrieved
   evidence or explains what remains unknown.

The controller can be one agent with several tools. Separate subagents are
optional; they may help isolate responsibilities, but add coordination and
review work. See :doc:`AI Agents <agents>` for the agent loop and tool design.

.. legacy-anchor:: when-to-use-it

Retrieval Workflow Selection
----------------------------

.. list-table:: Choose the simplest retrieval flow that meets the need
   :header-rows: 1
   :widths: 26 37 37

   * - Approach
     - Suitable when
     - Trade-offs
   * - Fixed RAG pipeline
     - Questions follow a known pattern and one retrieval step is enough.
     - Easier to measure and bound; may miss questions needing query refinement or multiple sources.
   * - Agentic retrieval
     - Questions vary, require multiple searches, or need a decision about which source to query next.
     - More flexible, but adds model calls, latency, cost, and orchestration failures.
   * - Human-assisted research
     - Sources conflict, access is restricted, or the result will guide a consequential decision.
     - Requires review time; keeps a person responsible for source selection and interpretation.

Do not assume that similarity search alone is enough, or that adding an agent
makes retrieval accurate. Evaluate retrieval and answer quality on examples
that reflect real questions. For indexing, ranking, citations, and monitoring,
see :doc:`Production RAG <production_rag/index>`.

Design and safety checks
------------------------

* **Bound the workflow.** Set maximum model calls, tool calls, parallel
  requests, response size, and elapsed time. Return a partial result or a clear
  failure when a limit is reached.
* **Limit source access.** Give each tool only the data and actions it needs.
  Enforce permissions in the application or source system, not in the prompt.
* **Treat retrieved content as untrusted.** A document or web page can contain
  instructions aimed at the model. Do not let retrieved text grant
  permissions or override application policy.
* **Keep search read-only by default.** Require a separate authorization path
  for writes, messages, purchases, deployments, or other external actions.
* **Preserve evidence.** Keep source identifiers and relevant excerpts with the
  answer. Check that citations refer to retrieved material; retrieval and
  citation checks still cannot guarantee that an answer is correct.
* **Handle partial failure.** Record timeouts and source errors. Do not silently
  treat missing results as proof that a fact is absent.
* **Measure the whole task.** Track answer quality, retrieval relevance,
  unanswered questions, tool errors, latency, and cost on representative
  cases. Compare against a simpler baseline.

Related topics
--------------

* :doc:`Production RAG <production_rag/index>` explains ingestion, retrieval,
  evaluation, and monitoring.
* :doc:`Vector Databases <vector_database/index>` covers embeddings and similarity
  search.
* :doc:`AI Agents <agents>` covers agent loops, state, and tool permissions.
* :doc:`Agent Protocols <agent_protocols/index>` covers MCP and other communication
  boundaries.
