.. _rag-system-design-scenarios:

RAG System Design Patterns and Production Scenarios
===================================================

Designing and troubleshooting production RAG systems requires translating isolated
components—extraction, chunking, hybrid retrieval, reranking, prompting, and
model adaptation—into resilient end-to-end architectures tailored to specific
workload constraints.

.. figure:: assets/rag-enterprise-hybrid-routing-architecture.svg
   :alt: End-to-end enterprise RAG system architecture showing PII redaction and layout-aware ingestion workers feeding hybrid vector, BM25, and SQL stores, alongside an intent router, RBAC pre-filtering, cross-encoder reranking, LLM Gateway, and citation validator.
   :align: center
   :width: 100%
   :class: topic-infographic

   Enterprise RAG reference architecture combining hybrid document indexing, intent routing to structured SQL and AST code stores, RBAC pre-filtering, and citation verification.

Reference Architecture: Enterprise Search Over 10,000+ PDFs
-----------------------------------------------------------

Consider building an enterprise knowledge assistant indexing 10,000 technical
and policy PDFs (averaging 20 pages per document, or ~200,000 total pages):

1. **Capacity Estimation:**
   At ~2 chunks per page (400–500 tokens with 15% overlap), the index holds
   roughly **400,000 vectors**. With 1,024-dimensional FP32 embeddings (4 KB per
   vector), raw vectors occupy ~1.6 GB, and an HNSW index (~2× graph overhead)
   comfortably fits in ~3.5–4 GB RAM (or <1 GB with scalar ``int8`` quantization).
2. **Asynchronous Ingestion Pipeline:**
   Enqueue PDF files from object storage through distributed ingestion workers:

   * Inspect layout blocks (``PyMuPDF``), extract tables cleanly (``pdfplumber``
     or declarative row sentences), and route scanned pages to OCR / VLM captioning
     (see :doc:`data_cleaning`).
   * Strip running headers/footers, prepend heading breadcrumbs, attach provenance
     and RBAC ``allowed_roles`` metadata, and store SHA-256 file fingerprints for
     incremental updates.
3. **Hybrid Retrieval & Filtering:**
   Index chunks into an engine supporting both dense HNSW and sparse BM25 with
   single-stage metadata pre-filtering (enforcing tenant and user ACLs before
   ranking). Fetch top 30 candidates via Reciprocal Rank Fusion (RRF), then
   cross-encoder rerank down to the top 4–6 passages.
4. **Synthesis, Caching, & Verification:**
   Route prompts through an :doc:`LLM Gateway <llm_gateway>` with exact/semantic
   caching, prompt prefix caching, and streaming SSE output. Enforce inline
   page citations (``[Source, p. 12]``), verify every citation ID against retrieved
   metadata, and return an explicit refusal when scores fall below calibrated bounds.

Diagnosing Retrieval vs. Generation Failures
--------------------------------------------

Separating retriever failures from generator failures prevents wasted tuning on
the wrong layer.

High-Recall Retrieval with Incorrect Answers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When manual inspection confirms the ground-truth evidence **is present** inside
the retrieved top-:math:`k` chunks, yet the final answer is wrong, hallucinated,
or omits key qualifiers:

* **Lost in the Middle:** Important chunks sit in the center of a crowded 15–20
  passage prompt where attention degrades. *Fix:* Prune to top 3–5 chunks with
  a cross-encoder and place highest-confidence evidence at start/end boundaries.
* **Contradicting or Stale Chunks:** Two versions of a policy appear together,
  causing the model to blend numbers. *Fix:* Purge superseded documents at
  ingestion and filter by ``status="current"``.
* **Insufficient Grounding Constraints or High Temperature:** Model extrapolates
  from pretraining memory. *Fix:* Lower ``temperature`` to ``0.0–0.2``, enforce
  strict context-only instructions with an explicit refusal fallback, and validate
  citations post-generation.
* **Quantitative / Multi-Step Arithmetic Failure:** Autoregressive token
  prediction struggles with summing figures across tables. *Fix:* Offload
  calculations to SQL queries or deterministic Python tool calls.

Correct Final Answers Despite Noisy Retrieval
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When frontier LLMs still manage to produce acceptable answers on easy tests even
though top-:math:`k` retrieval contains off-topic clutter, the system remains
fragile and expensive:

* **Hidden Latency & Cost Tax:** Unused distractor chunks inflate prompt tokens
  and increase Time-to-First-Token (TTFT).
* **Fragility Under Complexity:** As soon as a harder multi-hop query arrives,
  the noisy context triggers hallucinations or hits token ceilings.
* **Remediation:** Add a cross-encoder reranker, calibrate similarity and
  score-gap thresholds, apply strict metadata pre-filtering, remove boilerplate
  that flattens cosine variance, enable MMR diversity, and track **Context
  Precision** alongside end-to-end accuracy.

Handling Contradicting Documents and Temporal Conflicts
-------------------------------------------------------

Version deduplication (removing superseded ``v2`` files when ``v3`` arrives;
see :doc:`data_cleaning`) prevents stale policy conflicts. However, live corpora
sometimes contain legitimate competing facts—such as regional policy exceptions,
conflicting incident post-mortems, or evolving announcements:

1. **Metadata Authority & Recency Ranking:** Encode ``effective_date``,
   ``version``, and ``authority_tier`` (e.g., *signed contract* > *wiki draft* >
   *Slack message*) in chunk metadata, boosting authoritative and recent sources
   during reranking.
2. **Explicit Conflict-Disclosure Prompting:** Instruct the generator: *"If
   retrieved sources disagree, never average or blend conflicting numbers. State
   both claims explicitly along with their source titles and effective dates."*

.. _rag-structured-data:

Tables, Aggregations, and Quantitative Queries
----------------------------------------------

While individual row-level fact lookups work via Markdown tables or declarative
row sentences (:doc:`data_cleaning`), vector search and chunking fundamentally
fail **global aggregations and comparisons** (for example, *"What was our total
cloud spend in Q3 across all invoices exceeding \$5,000?"*):

* Top-:math:`k` retrieval fetches only a handful of rows rather than the full table.
* Language models should never perform financial arithmetic across fragmented text.

**Architectural Solution (Hybrid Structured Routing):**

1. Store tabular datasets, ledgers, and operational logs in a relational or
   analytical database (PostgreSQL, DuckDB, Snowflake).
2. Store **schema descriptions, metric definitions, and verified SQL examples**
   in the vector index.
3. Route quantitative questions through a **Text-to-SQL** or parameterized tool
   layer (enforcing read-only permissions, column allowlists, and user RBAC),
   returning exact computed aggregates to the generator for grounded explanation
   (see :doc:`../vector_database/operations`).

RAG Architecture for Source Code Repositories
---------------------------------------------

Retrieving code differs sharply from prose search because slicing mid-function
destroys syntactic meaning and variable names resist semantic paraphrasing:

1. **AST-Aware Parsing (Tree-sitter):** Split files strictly along class,
   method, and function Abstract Syntax Tree (AST) boundaries rather than fixed
   character counts (cross-reference :doc:`chunking_strategies`), attaching
   file path, module hierarchy, docstring, and symbol signature as headers.
2. **Repository Map & Dependency Context:** Index import graphs, call edges,
   and interface definitions so retrieving an implementation function can pull in
   its referenced data types or callers.
3. **Hybrid Code Search:** Combine exact lexical search (BM25 over exact symbol
   names, snake_case/camelCase tokens, and error messages) with code-tuned
   embedding models (e.g., ``voyage-code-3``).
4. **Git Commit-SHA Incremental Sync:** Trigger re-indexing on repository pushes
   using ``git diff`` against the stored commit SHA so only modified files are
   re-parsed and updated atomically.

Combining RAG and Fine-Tuning (RAFT and Adaptation)
---------------------------------------------------

While **RAG** excels at fresh, private, auditable facts and **fine-tuning** excels
at consistent formatting, domain style, and specialized syntax (see
:ref:`ai-fine-tuning-vs-rag`), mature systems frequently combine both:

* **Domain Behavior + Dynamic Facts:** Fine-tune a compact model via LoRA to
  speak in strict domain jargon or emit deterministic JSON schemas, while relying
  on RAG to inject live customer records and policy documents at inference time.
* **RAFT (Retrieval-Augmented Fine-Tuning):** Train the generator specifically on
  question + *oracle passage + distractor passages* pairs with Chain-of-Thought
  citations. RAFT teaches the model to ignore noisy distractor chunks and cite
  evidence reliably in niche technical domains (medical, legal, enterprise APIs).
* **Domain Retriever / Reranker Fine-Tuning:** Fine-tune the **embedding model**
  or **cross-encoder reranker** on positive/hard-negative domain query-passage
  pairs—often delivering far higher accuracy gains per engineering dollar than
  fine-tuning the generator LLM itself.

Multilingual RAG Architectures
------------------------------

Serving global users or cross-lingual document repositories introduces tokenizer,
embedding alignment, and lexical search challenges:

* **Unified Multilingual Encoders:** Use models trained across 50–100+ languages
  (such as ``bge-m3`` or ``multilingual-e5``) so a query in one language maps to
  semantically equivalent chunks in another language within a shared vector space.
* **Language-Aware BM25 Analyzers:** Standard English stemmers break non-Latin
  scripts and morphologically rich languages. Route hybrid keyword matching to
  language-specific analyzers (or dense + learned sparse multi-vector retrieval)
  tagged by detected ``language`` metadata.
* **Cross-Lingual Citation Preservation:** Retrieve documents in their original
  language, instruct the LLM to respond in the user's query language, and retain
  links to the original untranslated passage so reviewers can verify primary
  evidence directly. (Translate-query-to-corpus-language is a viable fallback
  when corpus documents are strictly monolingual and domain terminology translates
  cleanly.)

Comprehensive RAG Failure Mode Taxonomy
---------------------------------------

Production RAG systems typically fail across identifiable pipeline boundaries
(building on the seven canonical RAG failure modes identified in empirical studies
and production telemetry):

.. list-table:: End-to-End RAG Failure Modes and Architectural Mitigations
   :header-rows: 1
   :widths: 22 36 42

   * - Failure Mode
     - Pipeline Location & Root Cause
     - Architectural Mitigation
   * - **Missing Content**
     - Ingestion / Corpus: Source absent, OCR failed, or silent embedding truncation dropped tail text.
     - Audit extraction outputs, add OCR/VLM figure parsing, enforce pre-index token-limit gates, and add explicit abstention.
   * - **Missed Top-Ranked Evidence**
     - First-Stage Retrieval: Answer exists in index, but ranked below top-:math:`k` cutoff.
     - Enable BM25 + dense hybrid RRF, prepend heading breadcrumbs, broaden :math:`k_{\text{retrieve}}` with cross-encoder reranking.
   * - **Not in Context (Lost After Consolidation)**
     - Post-Retrieval Pruning: Relevant chunk retrieved initially, then dropped by token truncation or post-filtering.
     - Enforce RBAC pre-filtering at DB layer, deduplicate near-identical chunks, and apply MMR diversity before capping.
   * - **Not Extracted (Lost in the Middle)**
     - Generator Attention: Evidence sits inside prompt, yet model overlooks it or hallucinates from memory.
     - Reduce prompt clutter to top 3–5 reranked chunks, order critical evidence at boundaries, and set ``temperature <= 0.2``.
   * - **Wrong Format or Schema**
     - Output Contract: Answer omits citations, breaks JSON structure, or violates length rules.
     - Use schema-constrained structured outputs, Pydantic validation, and few-shot format exemplars.
   * - **Incorrect Specificity / Scope**
     - Query / Chunk Mismatch: Response is overly broad or cites wrong policy tier/version.
     - Apply query decomposition, metadata filtering (``status="current"``, region, tier), or parent-document retrieval.
   * - **Incomplete / Unresolved Contradiction**
     - Synthesis / Multi-Hop: Query spans multiple sources or conflicting policies; model answers partially or blends facts.
     - Use multi-hop / iterative retrieval, GraphRAG for entity links, and conflict-disclosure prompting.

Related Topics
--------------

* :doc:`data_cleaning` covers layout-aware extraction, deduplication, and version deprecation.
* :doc:`chunking_strategies` covers AST code splitting, parent-document retrieval, and contextual chunking.
* :doc:`retrieval_and_generation` covers BM25, RRF, MMR, cross-encoder reranking, and synthesis chains.
* :doc:`advanced_retrieval` covers query transformations, ColBERT, GraphRAG, and multimodal RAG.
* :doc:`operations` covers RAGAS evaluation metrics, golden datasets, latency/scaling, and PII privacy.
* :doc:`../ai_engineering_concepts/fine_tuning` covers LoRA trade-offs and RAG vs. fine-tuning decision boundaries.
