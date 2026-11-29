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
     - Real-time; updating an index or database immediately reflects in new answers.
     - Static; requires re-running training jobs and re-deploying model weights.
   * - **Attribution & Audit**
     - Strict source citations (document ID, page number, database primary key).
     - Black-box weights; cannot trace a specific token to a source record.
   * - **Hallucination Risk**
     - Low when constrained to context; verifiable via citation checks.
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

.. list-table:: RAG lifecycle stages and canonical guides
   :header-rows: 1
   :widths: 13 47 40

   * - Stage
     - Focus areas
     - Guide
   * - **01 Ingest**
     - Parse and clean sources; retain metadata and access scope; synchronize changes.
     - :doc:`data_cleaning` and :doc:`ingestion`
   * - **02 Chunk**
     - Fixed-size, structure-aware, semantic, overlap, and parent-child approaches.
     - :doc:`chunking_strategies`
   * - **03 Embed**
     - Model and dimension choice, compatible query and document vectors, batching, and re-embedding.
     - :doc:`ingestion` and :doc:`../vector_database/index`
   * - **04 Store**
     - Dense and keyword indexes, approximate nearest-neighbor search, quantization, and metadata filters.
     - :doc:`../vector_database/index` and :doc:`retrieval_and_generation`
   * - **05 Retrieve**
     - Query rewriting, hybrid search, candidate limits, Reciprocal Rank Fusion, and reranking.
     - :doc:`retrieval_and_generation` and :doc:`advanced_retrieval`
   * - **06 Generate**
     - Augment and pack context; ground prompts; add citations; abstain when unsupported; cache repeated prompts.
     - :doc:`retrieval_and_generation` and :doc:`llm_gateway`
   * - **07 Evaluate**
     - Golden datasets, Recall@k, faithfulness, answer relevance, and model-assisted judging.
     - :doc:`operations`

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
