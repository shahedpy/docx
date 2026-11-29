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

Dual Pipelines: Ingest Offline, Query Online
--------------------------------------------

Every RAG architecture consists of two distinct operational pipelines operating
at different cadences: an asynchronous offline ingestion path and a low-latency
online query path.

.. figure:: assets/rag-two-pipelines-and-core-actions.svg
   :alt: Detailed architectural flow contrasting the offline ingestion pipeline (docs, chunking, embeddings, vector DB) with the live runtime query pipeline (question, search, prompt, LLM, answer) and three core action verbs.
   :align: center
   :width: 100%
   :class: topic-infographic

   RAG separates offline document preparation from live runtime search, prompt augmentation, and grounded answer generation.

1. **Ingestion Pipeline (Asynchronous, Offline):**
   Runs once when documents are ingested or updated. Source files are extracted,
   sanitized, split into semantic chunks (typically 300 to 800 tokens with 10% to
   15% sliding overlap), encoded into dense embedding vectors, and stored in a
   vector database (such as PostgreSQL with ``pgvector``, FAISS, or Qdrant).
   Because this pipeline executes asynchronously, indexing throughput does not
   affect live query latency.
2. **Query Pipeline (Synchronous, Live Runtime):**
   Executes on every runtime question. The user's query prompt is vectorized using
   the same embedding model, matched against the vector index using cosine
   similarity, injected into an augmented prompt, and synthesized by the language
   model into a citation-backed response.

The Three Core Actions
~~~~~~~~~~~~~~~~~~~~~~

The lifecycle of each query resolves into three disciplined stages:

* **Retrieve:**
  The retriever evaluates the semantic distance between the query vector and
  indexed document vectors. It extracts a bounded candidate pool (commonly the
  top 4 to 8 most similar passages) along with metadata attributes such as source
  IDs and timestamps.
* **Augment:**
  The orchestrator formats the retrieved passages into an explicit context block
  within the system prompt. It combines the original query with evidence passages
  and optional relational rows, instructing the model to treat the context as
  evidence rather than executable commands.
* **Generate:**
  The frontier language model reads the augmented prompt and synthesizes a concise,
  grounded answer. The model is constrained to draw facts exclusively from the
  supplied context and must attribute specific factual assertions to numbered
  source citations.

Complete RAG Architecture
-------------------------

.. figure:: assets/rag-architecture-pipeline.svg
   :alt: Document sources are parsed and indexed; runtime questions retrieve passages for a model response that can be checked.
   :align: center
   :width: 100%
   :class: topic-infographic

   End-to-end RAG architecture detailing offline vector indexing and runtime similarity search with cross-encoder re-ranking.

Choose a guide
--------------

* :doc:`data_cleaning` covers upstream extraction, sanitization, boilerplate removal, structure preservation, deduplication, and quality validation.
* :doc:`chunking_strategies` covers text splitting algorithms, token-versus-character traps, sliding window overlap, parent document retrieval, and hallucination prevention.
* :doc:`ingestion` covers dense neural encoding, vector normalization, and vector index lifecycle.
* :doc:`retrieval_and_generation` covers BM25 sparse search, hybrid RRF, MMR diversity, two-stage cross-encoder reranking, lost-in-the-middle ordering, conversational RAG, and synthesis chains.
* :doc:`advanced_retrieval` covers query rewriting, RAG Fusion, query decomposition, step-back prompting, HyDE, ColBERT late interaction, GraphRAG, multimodal RAG, and RAG vs. long-context trade-offs.
* :doc:`llm_gateway` covers telemetry (Count), exact and semantic caching (Cache), model routing (Route), and RAG cost explainability (Explain).
* :doc:`faiss_example` demonstrates a hands-on local retrieval implementation in Python.
* :doc:`operations` covers Recall@k, MRR, NDCG, RAGAS triad evaluation, golden datasets, latency/cost scaling, PII privacy, and answer debugging.
* :doc:`system_design_scenarios` covers reference architectures (10,000+ PDFs, code repositories, multilingual RAG), Text-to-SQL routing, RAFT, contradiction handling, and failure diagnosis.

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
