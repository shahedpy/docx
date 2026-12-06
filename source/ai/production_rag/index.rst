.. _production-rag:

.. _ai-rag:

Production RAG
==============

Retrieval-augmented generation (RAG) grounds language models in private,
verifiable source material. Instead of attempting to memorize domain facts
statically within model weights, RAG retrieves authoritative passages dynamically
and supplies them to the model alongside the user's prompt.

For a workload-driven comparison of retrieval and agent tooling, see
:doc:`Selecting Frameworks for RAG and Agent Workflows <../framework_selection>`.

.. figure:: assets/rag-enterprise-data-grounding.svg
   :alt: Conceptual diagram showing enterprise client applications querying a central RAG orchestrator that retrieves multi-format data across PDFs, SQL logs, runbooks, billing APIs, wikis, and chat threads without retraining.
   :align: center
   :width: 100%
   :class: topic-infographic

   RAG connects heterogeneous enterprise data sources to language models just-in-time, bypassing expensive model retraining.

.. _rag-fundamentals:

The Grounding Paradigm: Context Over Retraining
-----------------------------------------------

Pretrained foundation models possess general linguistic reasoning and broad public
knowledge, but they do not know your organization's private data, internal
runbooks, live operational metrics, or customer agreements.

Engineering teams frequently evaluate two strategies to bridge this gap:

1. **Model Fine-Tuning:**
   Fine-tuning updates model weights through supervised backpropagation. While
   effective for altering style, formatting, linguistic tone, or task syntax,
   it is ill-suited for factual knowledge storage. Weights remain frozen after
   training; updating facts requires recurring, expensive GPU training runs.
   Furthermore, fine-tuned models can still hallucinate plausibly sounding claims
   without providing inspectable source citations.
2. **Retrieval-Augmented Generation (RAG):**
   RAG treats the language model strictly as an inference and synthesis engine.
   Factual knowledge resides externally within searchable vector indexes,
   relational databases, and document stores. When a question arrives, the system
   fetches the relevant text chunks and operational rows, inserting them into the
   prompt window.

.. list-table:: Architectural Trade-Offs: RAG vs. Fine-Tuning
   :header-rows: 1
   :widths: 24 38 38

   * - Dimension
     - Retrieval-Augmented Generation (RAG)
     - Model Fine-Tuning
   * - **Knowledge Freshness**
     - Depends on source synchronization, index publication, and cache invalidation.
     - Static; requires re-running training jobs and re-deploying model weights.
   * - **Attribution & Audit**
     - Can attach source identifiers and verify that cited passages support the answer.
     - Black-box weights; cannot trace a specific token to a source record.
   * - **Hallucination Risk**
     - Depends on evidence quality, context selection, and claim verification.
     - Moderate to high; model generates unsupported claims from memory.
   * - **Data Privacy & Scope**
     - Enforces per-user access control and tenant isolation before context assembly.
     - All training data is baked into shared weights, risking leakage across tenants.
   * - **Operational Cost**
     - Search and storage infrastructure (vector DB, embeddings, cache).
     - GPU training clusters, dataset curation, and specialized model serving.

Multi-Format Enterprise Data Grounding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In RAG, the **knowledge base** is the curated, governed collection of external
source documents, structured records, derived chunks, metadata, and searchable
indexes from which the retriever pulls grounding context. Keeping the knowledge
base external to model weights lets teams update facts continuously, enforce
tenant access control, and trace every answer back to authoritative records.

A production RAG knowledge base unifies disparate internal formats:

* **Unstructured Documents (PDF, DOCX, Markdown):** Vendor rate cards, contract terms, service level agreements (SLAs), and compliance policies.
* **Structured Operational Databases (SQL):** Token usage telemetry, request logs, financial ledgers, and operational metrics.
* **Engineering Runbooks and Playbooks:** Standard operating procedures, deployment guides, and incident troubleshooting trees.
* **REST & Cloud Billing APIs:** Provider rate cards, dynamic exchange rates, and monthly invoice aggregates.
* **Knowledge Management Wikis (Confluence, Notion):** Architecture decision records (ADRs), product specifications, and team guidelines.
* **Communication Threads (Slack, Teams):** Post-mortem summaries, incident triage channels, and engineering consensus.

Seven Stages: Prepare, Retrieve, Generate, Evaluate
-------------------------------------------------------

Production RAG combines an offline path that prepares and indexes source data,
an online path that retrieves evidence and generates answers, and a recurring
evaluation loop. The stages below link each part of the lifecycle to its
canonical guide.

.. figure:: assets/rag-seven-stage-lifecycle.svg
   :alt: Seven-stage RAG lifecycle: offline ingestion, chunking, embedding, and storage feed online retrieval and generation; evaluation uses a golden set, retrieval recall, faithfulness, and relevance to guide improvements.
   :align: center
   :width: 100%
   :class: topic-infographic

   The first four stages prepare the index; retrieval and generation run for each query; evaluation checks both evidence and answers.

.. list-table:: Production RAG reading map
   :header-rows: 1
   :widths: 24 76

   * - Learning stage
     - Topics
   * - Foundations
     - :ref:`RAG fundamentals <rag-fundamentals>`,
       :ref:`Reference architecture <rag-reference-architecture>`
   * - Ingestion and indexing
     - :ref:`Ingestion and parsing <rag-document-parsing>`,
       :doc:`Chunking strategies <chunking_strategies>`,
       :ref:`Chunk size, overlap, and metadata <rag-chunk-overlap>`,
       :ref:`Embeddings <rag-embedding-lifecycle>`,
       :doc:`Approximate nearest-neighbor indexes <../vector_database/indexing_algorithms>`,
       :doc:`Vector database selection <../vector_database/database_selection>`
   * - Retrieval
     - :ref:`Retrieval fundamentals <rag-retrieval-fundamentals>`,
       :ref:`Hybrid search <rag-hybrid-search>`,
       :ref:`Reranking <rag-reranking>`,
       :ref:`Query transformation <rag-query-transformation>`,
       :ref:`Filtering, routing, and access control <rag-retrieval-filters>`
   * - Generation
     - :ref:`Context assembly and prompting <rag-context-assembly>`,
       :ref:`Grounded generation and citations <rag-citation-verification>`
   * - Advanced patterns
     - :ref:`Small-to-big and contextual retrieval <rag-small-to-big>`,
       :ref:`GraphRAG <rag-graph-retrieval>`,
       :doc:`Agentic RAG <../agentic_rag>`,
       :ref:`Multimodal retrieval <rag-multimodal-architectures>` and
       :ref:`structured data <rag-structured-data>`
   * - Evaluation
     - :ref:`Evaluation metrics <rag-evaluation-metrics>`,
       :ref:`Evaluation pipeline <rag-evaluation-runs>`
   * - Production
     - :ref:`Latency and cost <rag-latency-cost>`,
       :ref:`Freshness and data operations <rag-index-synchronization>`,
       :ref:`Observability and monitoring <rag-monitoring>`,
       :doc:`Security and guardrails <../ai_engineering_concepts/prompt_injection_security>`,
       :ref:`Debugging playbook <rag-debugging>`

.. _rag-reference-architecture:

Complete RAG Architecture
-------------------------

.. figure:: assets/rag-architecture-pipeline.svg
   :alt: Document sources are parsed and indexed; runtime questions retrieve passages for a model response that can be checked.
   :align: center
   :width: 100%
   :class: topic-infographic

   End-to-end RAG architecture detailing offline vector indexing and runtime similarity search with cross-encoder re-ranking.

Implementation and Advanced Topics
----------------------------------

* :doc:`faiss_example` demonstrates a hands-on local vector indexing and retrieval implementation in Python.
* :doc:`system_design_scenarios` develops reference architectures for large corpora, code and multilingual search, structured-data routing, and production failure analysis.

An implementation usually combines a retriever, an index or search service,
an LLM gateway, and a language model. The application owns the surrounding work:
source provenance, tenant authorization, answer validation, and operational
monitoring.

Start with :doc:`../vector_database/index` for vector search fundamentals. For
precomputed KV-cache grounding of bounded, static corpora and RAG vs. CAG
trade-offs, see :doc:`../cache_augmented_generation`. For
agent-led multi-hop retrieval workflows, see :doc:`../agentic_rag`. For a
structured learning progression from software foundations to production AI systems, see
the :doc:`Artificial Intelligence curriculum <../index>`.

.. toctree::
   :maxdepth: 1

   data_cleaning
   chunking_strategies
   ingestion
   retrieval_and_generation
   advanced_retrieval
   llm_gateway
   faiss_example
   operations
   system_design_scenarios
