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

Adaptive, Corrective, and Self-Correcting RAG Loops
---------------------------------------------------

Modern retrieval architectures apply targeted control loops between standard
one-shot RAG and fully autonomous multi-agent workflows. Rather than executing
blind retrieval on every prompt, these patterns route by query complexity,
grade retrieved evidence, and verify claims iteratively.

.. figure:: assets/rag-adaptive-crag-self-rag-loops.svg
   :alt: Control-flow comparison of Adaptive RAG complexity routing, Corrective RAG retrieval grading with web fallback, and Self-RAG inline reflection tokens for relevance, support, and utility.
   :align: center
   :width: 100%
   :class: topic-infographic

   Dynamic RAG control topologies: Adaptive RAG routes by complexity, CRAG repairs poor retrieval with external fallback, and Self-RAG verifies relevance and claim support.

Adaptive RAG (Complexity-Based Routing)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Not every user query needs the same retrieval pipeline. **Adaptive RAG** uses a
lightweight query-complexity classifier or router ahead of execution to select
the lowest-cost path capable of answering accurately:

* **No Retrieval (Direct Generation):** For general definitions or non-corpus
  tasks where grounded enterprise retrieval adds zero value.
* **Single-Step RAG:** For straightforward factual lookups answerable in one
  hybrid search pass.
* **Multi-Step Iterative RAG:** For complex analytical or multi-hop queries that
  require sequential query decomposition and evidence accumulation.

Corrective RAG (CRAG)
~~~~~~~~~~~~~~~~~~~~~

Standard RAG silently feeds low-quality or off-topic retrieved chunks to the
generator, guaranteeing poor answers. **Corrective RAG (CRAG)** inserts an
explicit **retrieval evaluator** immediately after first-stage retrieval:

* **Correct:** At least one chunk passes the confidence threshold. CRAG applies a
  *decompose-then-recompose* refinement filter to strip noisy sentences into clean
  knowledge strips before generation.
* **Incorrect:** Retrieved internal chunks fail relevance grading. CRAG discards
  the irrelevant local chunks and triggers a **fallback external search** (such as
  an approved web search or secondary database lookup) to gather valid context.
* **Ambiguous:** Combines refined internal knowledge strips with external fallback
  search to fill missing evidence gaps.

Self-RAG (Reflection and Critique Tokens)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Self-RAG** trains or prompts the generator to emit structured self-reflection
tokens at each step of the pipeline:

1. **Retrieval Decision (*Retrieve*):** Decides dynamically whether external
   retrieval is required before answering.
2. **Relevance Check (*ISREL*):** Scores each retrieved passage independently for
   relevance to the query before using it.
3. **Support / Groundedness Check (*ISSUP*):** Verifies whether generated claims
   are fully supported, partially supported, or unsupported by the cited passage.
4. **Utility Check (*ISUSE*):** Grades the overall completeness and usefulness of
   the candidate response, selecting the highest-scoring beam or triggering a
   corrective retry.

Multi-Hop Reasoning in RAG
~~~~~~~~~~~~~~~~~~~~~~~~~~

**Multi-hop reasoning** solves questions where no single document contains the
complete answer, because the entity required for the second lookup is only
discovered by reading the first retrieval result (for example, *"Which cloud
region hosts the backup database for the team that owns Billing Service v2?"*):

1. **Hop 1:** Retrieve Billing Service v2 ownership records → discovers *Platform
   Payments Team*.
2. **Hop 2:** Formulate a new query for *Platform Payments Team backup database
   region* → retrieves infrastructure manifest naming ``eu-central-1``.
3. **Synthesis:** Combine both hops with explicit per-hop citations while obeying
   strict maximum iteration and token circuit breakers.

.. list-table:: Comparison of Dynamic RAG Architectures
   :header-rows: 1
   :widths: 20 26 27 27

   * - Architecture
     - Core Decision Gate
     - Latency & Cost Profile
     - Primary Strength
   * - **Adaptive RAG**
     - Pre-retrieval query complexity classifier.
     - Saves latency on simple queries; scales compute only when needed.
     - Avoids over-engineering trivial prompts while supporting deep queries.
   * - **Corrective RAG (CRAG)**
     - Post-retrieval relevance evaluator + external fallback.
     - Moderate (1 evaluator call + optional fallback).
     - Prevents stale or incomplete local indexes from poisoning answers.
   * - **Self-RAG**
     - Inline critique grades (*Retrieve*, *ISREL*, *ISSUP*, *ISUSE*).
     - Moderate–High (critique passes per candidate).
     - Enforces passage-level relevance and factual groundedness per claim.
   * - **Agentic / Multi-Hop**
     - Autonomous ReAct / tool-calling loop with sub-queries.
     - Highest (multi-turn LLM + tool loops).
     - Handles open-ended multi-source investigation across vector, SQL, and APIs.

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
* :doc:`Advanced RAG Retrieval <production_rag/advanced_retrieval>` covers query
  rewriting, RAG Fusion, HyDE, ColBERT, GraphRAG, and multimodal RAG.
* :doc:`RAG System Design Scenarios <production_rag/system_design_scenarios>`
  covers enterprise blueprints, code RAG, multilingual RAG, and failure triage.
* :doc:`Vector Databases <vector_database/index>` covers embeddings and similarity
  search.
* :doc:`AI Agents <agents>` covers agent loops, state, and tool permissions.
* :doc:`Agent Protocols <agent_protocols/index>` covers MCP and other communication
  boundaries.
