.. _rag-advanced-retrieval:

Advanced RAG Retrieval and Multimodal Architectures
===================================================

Standard single-query dense retrieval performs well on direct factual lookups,
but breaks down when queries are under-specified, comparative, multi-part,
visually grounded, or span global corpus relationships. Advanced retrieval
architectures transform queries before search, preserve token-level matching,
incorporate knowledge graphs, and index visual documents natively.

.. figure:: assets/rag-query-transformation-patterns.svg
   :alt: Five query transformation pipelines showing Query Rewriting, Multi-Query with RAG Fusion, Query Decomposition, Step-Back Prompting, and HyDE reshaping user queries prior to vector retrieval.
   :align: center
   :width: 100%
   :class: topic-infographic

   Query transformation techniques reshape ambiguous, multi-part, or short queries before index search to boost retrieval recall.

.. _rag-query-transformation:

Query Transformation Techniques
-------------------------------

Rather than embedding the raw user prompt directly, query transformation adds a
lightweight pre-retrieval step that bridges phrasing mismatches between user
questions and source documents.

Query Rewriting
~~~~~~~~~~~~~~~

**Query rewriting** reformulates an ambiguous, conversational, or noisy user
input into a crisp search string:

* **Conversational Coreference Resolution:** Replaces pronouns (``"it"``, ``"that policy"``)
  using prior chat turns so the search query stands on its own.
* **Vocabulary & Acronym Expansion:** Expands internal shorthand or normalizes
  typos into canonical terminology present in the corpus.
* **Separation of Concerns:** Keep the rewritten query strictly for retrieval;
  pass the original user prompt to the generator so conversational nuance is
  preserved.

Multi-Query Retrieval and RAG Fusion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A single user phrasing often misses relevant documents written with different
terminology or structure.

* **Multi-Query Retrieval:** Prompts a fast LLM to generate 3 to 5 diverse
  rewordings or perspectives of the original query, runs vector/hybrid retrieval
  for every variant in parallel, and takes the deduplicated union of passages.
* **RAG Fusion:** Extends multi-query retrieval by scoring and combining all
  parallel candidate lists via **Reciprocal Rank Fusion (RRF)** (see
  :doc:`retrieval_and_generation`). Passages consistently surfaced across multiple
  query formulations rise to the top of the final ranking, filtering out single-query
  noise.

Query Decomposition
~~~~~~~~~~~~~~~~~~~

Compound and comparative questions (for example, *"Compare authentication latency
and failover guarantees between Gateway v1 and Gateway v2"*) blend multiple
topics into one vector, diluting cosine similarity with documents focused on
only one half of the question.

**Query decomposition** splits a compound question into independent atomic
sub-queries:

1. Sub-query A: *"Gateway v1 authentication latency and failover guarantees"*
2. Sub-query B: *"Gateway v2 authentication latency and failover guarantees"*

The retriever fetches dedicated evidence for each sub-query independently, then
merges the grounded facts into a structured comparative prompt.

Step-Back Prompting in RAG
~~~~~~~~~~~~~~~~~~~~~~~~~~

When users ask hyper-specific troubleshooting questions (for instance, *"Why did
my PostgreSQL HNSW build fail with maintenance_work_mem error at 2M rows?"*),
retrieving only narrow error logs often omits foundational architectural rules.

**Step-back prompting** generates a broader, higher-level "step-back" query
alongside the specific query (e.g., *"How does pgvector HNSW memory allocation
work during index construction?"*). Retrieving both the specific error passage
and the foundational principle gives the generator complete reasoning context.

Hypothetical Document Embeddings (HyDE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Short questions (*"refund rules for opened laptops"*) differ stylistically and
statistically from dense encyclopedic or policy documents, creating **query-document
asymmetry** in embedding space.

**HyDE (Hypothetical Document Embeddings)** bridges this gap in three steps:

1. Prompt an LLM (without retrieval) to draft a plausible **hypothetical passage**
   that looks like an answer to the question.
2. Embed the **hypothetical document** rather than the raw user question.
3. Search the vector index using the hypothetical passage's embedding—which sits
   closer geometrically to real corpus documents—then discard the synthetic text
   and generate the final answer strictly from the retrieved real chunks.

.. warning::

   **HyDE Failure Modes:** HyDE adds extra LLM generation latency on every
   search and can degrade precision on exact entity codes, internal product
   acronyms, or unknown private names where the model's synthetic draft hallucinates
   misleading vocabulary. Reserve HyDE for conceptual open-ended questions where
   evaluation proves recall gains.

.. list-table:: Query Transformation Pattern Trade-Offs
   :header-rows: 1
   :widths: 20 22 18 40

   * - Technique
     - Mechanism
     - Added Latency
     - Best Fit & Primary Risk
   * - **Query Rewriting**
     - Normalize/resolve pronouns into standalone search string.
     - Low (1 small LLM call)
     - Multi-turn chat and noisy user queries; low risk if evaluated.
   * - **Multi-Query / RAG Fusion**
     - Parallel query variants fused via union or RRF ranking.
     - Low–Moderate (parallel calls)
     - Ambiguous terminology; increases retrieval compute by :math:`N\times`.
   * - **Query Decomposition**
     - Split multi-part questions into atomic sub-queries.
     - Moderate (parallel sub-searches)
     - Comparative and multi-entity questions; requires clean sub-answer synthesis.
   * - **Step-Back Prompting**
     - Generate abstracted conceptual query alongside original query.
     - Moderate
     - Deep technical troubleshooting; can retrieve overly generic text if overused.
   * - **HyDE**
     - Embed a synthetic hypothetical answer instead of the query.
     - High (pre-retrieval generation)
     - Conceptual vocabulary mismatch; harmful on exact SKUs or unknown jargon.

.. _rag-late-interaction-colbert:

Late Interaction Retrieval (ColBERT)
------------------------------------

Standard bi-encoders compress an entire chunk into one pooled vector (fast, low
storage, but prone to semantic averaging), while cross-encoders attend across all
query-document token pairs simultaneously (accurate, but too slow to scan
millions of passages).

**Late Interaction (ColBERT)** bridges both extremes by storing **per-token
contextual embeddings** for documents offline and computing fine-grained
token-level similarity at query time via the **MaxSim** operator:

.. math::

   \text{Score}(Q, D) = \sum_{i=1}^{|Q|} \max_{j=1}^{|D|} \left( \mathbf{q}_i \cdot \mathbf{d}_j \right)

For every query token vector :math:`\mathbf{q}_i`, MaxSim finds its strongest
matching token vector :math:`\mathbf{d}_j` inside document :math:`D`, then sums
those maximum similarities across the query. Because document token vectors are
pre-computed offline (typically compressed to 128 dimensions with residual
quantization, as in PLAID), late interaction delivers near-cross-encoder precision
at sub-second scale—at the cost of roughly 10×–30× higher index storage than
single-vector embeddings.

For upstream context-preservation techniques that pair naturally with advanced
retrieval—specifically **Parent-Document / Small-to-Big Retrieval** and
**Contextual Retrieval**—see :doc:`chunking_strategies`. For two-stage
**Bi-Encoder + Cross-Encoder** funnels, see :doc:`retrieval_and_generation`.

GraphRAG and Multimodal RAG Architectures
-----------------------------------------

.. figure:: assets/rag-graphrag-and-multimodal-patterns.svg
   :alt: Dual comparison showing GraphRAG entity-relation extraction and Leiden community summaries for global and local traversal alongside three Multimodal RAG pipelines (VLM captioning, CLIP dual-encoder, and ColPali page vision).
   :align: center
   :width: 100%
   :class: topic-infographic

   Specialized architectures: GraphRAG structures entity relationships and global themes, while Multimodal RAG indexes diagrams, charts, and PDF pages directly.

.. _rag-graph-retrieval:

GraphRAG and Knowledge Graph Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Standard chunk-based RAG struggles with **global sensemaking** questions
(*"What are the recurring compliance risks across 5,000 quarterly audit reports?"*)
and **multi-hop structural traversals** (*"Which supplier components affect
Product Line X through Tier-2 sub-assemblies?"*), because answers are scattered
across hundreds of disconnected chunks rather than sitting inside top-5 passages.

**GraphRAG** solves this by structuring the corpus into a **Knowledge Graph**
during offline ingestion:

1. **Entity & Relationship Extraction:** An LLM extracts typed entities (people,
   systems, clauses, dependencies) and directed edges from each chunk.
2. **Community Detection & Summarization:** Clustering algorithms (such as
   hierarchical Leiden community detection) group densely connected nodes into
   thematic communities and pre-generate summaries at multiple hierarchy levels.
3. **Dual Retrieval Modes:**

   * *Local Search:* Anchors on query entities and traverses 1–2 graph hops plus
     linked text chunks for precision entity reasoning.
   * *Global Search:* Executes map-reduce synthesis across pre-computed community
     summaries to answer corpus-wide thematic questions.

**When to Add a Knowledge Graph vs. Standard Hybrid RAG:**

* **Keep Standard Hybrid RAG** when questions target localized passages, policies,
  or well-bounded lookup facts—it is vastly cheaper to ingest, update, and
  operate.
* **Add a Knowledge Graph / GraphRAG** only when evaluation confirms failures on
  multi-hop entity joins, structured dependency paths, or whole-corpus thematic
  aggregations, and your team can afford higher ingestion LLM token costs and
  graph synchronization workflows.

.. _rag-multimodal-architectures:

Multimodal RAG Architectures
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Real enterprise knowledge lives in charts, architectural schematics, tables,
screenshots, and visually complex PDFs. Three production patterns handle
multimodal corpora:

1. **Caption-to-Text Indexing (VLM Extraction):** During ingestion, detect figures
   and charts, generate rich textual descriptions with a Vision-Language Model
   (VLM), and embed those descriptions in the standard text vector index while
   linking the raw image path in metadata. Simplest to deploy with existing text
   pipelines.
2. **Shared Contrastive Space (CLIP / SigLIP) + VLM Generation:** Embed images
   and text queries into a unified multimodal coordinate space (see
   :doc:`../vector_database/embedding_pipeline`), retrieve top-:math:`k` image
   candidates directly, and pass the raw image pixels alongside text chunks into
   a multimodal generator.
3. **Vision-Native Page Retrieval (ColPali / Vision Late Interaction):** Render
   each PDF page directly as an image, encode page patches with a Vision-Language
   encoder into multi-vector MaxSim representations, and retrieve whole page images
   without brittle OCR or layout parsers—ideal for dense slide decks, engineering
   blueprints, and complex financial layouts.

RAG vs. Long-Context Language Models
------------------------------------

Modern language models support context windows of 128k to 1M+ tokens, raising an
architectural trade-off: when should an application use RAG instead of passing
entire documents into a long-context prompt?

.. list-table:: Architectural Comparison: Targeted RAG vs. Long-Context Prompting
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Targeted RAG Pipeline
     - Long-Context Full-Corpus Prompting
   * - **Corpus Scale**
     - Scales seamlessly from thousands to billions of documents.
     - Hard ceiling at the model's context window (typically <1M tokens).
   * - **Cost & Prefill Latency**
     - Low; processes only 1k–4k retrieved tokens per query.
     - High; repeated 100k–500k prefill consumes heavy compute and raises TTFT (unless prompt-cached).
   * - **Access Control (RBAC)**
     - Enforces per-user document filtering before text enters the prompt.
     - Requires building a bespoke filtered prompt per permission group, breaking shared prefix caches.
   * - **Attention Precision**
     - High signal-to-noise ratio when reranked properly.
     - Vulnerable to mid-context attention drift ("lost in the middle") across noisy pages.
   * - **Whole-Document Synthesis**
     - Can miss distributed cross-document nuances if retrieval recall lags.
     - Strong when a single self-contained 50-page contract must be read end to end.

**The Hybrid Production Pattern:** Long-context models and RAG are complementary,
not mutually exclusive. Use long-context models when analyzing one self-contained
artifact (for example, auditing a single 80-page contract), and use **RAG + Long
Context** at enterprise scale—using retrieval to narrow millions of chunks down
to the top 20–40k tokens of authorized, high-signal evidence for deep synthesis.
When a bounded, stable knowledge base is queried repeatedly and its KV cache can
be precomputed across requests, see :doc:`../cache_augmented_generation` for the
**Cache-Augmented Generation (CAG)** pattern and full RAG vs. CAG comparison.

Related Topics
--------------

* :doc:`../cache_augmented_generation` compares query-time RAG retrieval against precomputed KV-cache grounding (CAG) and hybrid patterns.

* :doc:`retrieval_and_generation` covers BM25, hybrid search, RRF, MMR, cross-encoder reranking, and synthesis chains.
* :doc:`chunking_strategies` covers parent-document (small-to-big) retrieval and contextual chunk grounding.
* :doc:`../agentic_rag` covers Adaptive RAG, Corrective RAG (CRAG), Self-RAG, and multi-hop reasoning loops.
* :doc:`../vector_database/embedding_pipeline` covers token vs. pooled embeddings, Matryoshka truncation, and multimodal encoders.
* :doc:`system_design_scenarios` covers end-to-end architecture blueprints and production failure triage.
