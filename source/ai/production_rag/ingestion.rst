RAG Ingestion: Sources, Chunking, and Indexing
==============================================

Ingestion turns source files or records into searchable, attributable content.
Parsing quality sets a ceiling on every later stage: a retriever cannot find
text that was dropped, garbled, or attached to the wrong page during
extraction.

For the complete upstream document preparation guide—covering multi-column
extraction, table serialization, Unicode normalisation, ligature repair,
boilerplate removal, and multi-tier deduplication—see :doc:`data_cleaning`.

Design the ingestion job to:

1. **Handle formats explicitly.** Select and validate parsers for the formats
   in the corpus. Preserve headings, tables, code, page or section boundaries,
   and other structure when they affect meaning.
2. **Keep useful provenance.** Store a stable source ID, source URI or path,
   title, section, page or location, update time, and applicable access scope.
   Keep the original source or an immutable reference when policy permits.
3. **Normalize with care.** Remove repeated headers, footers, and irrelevant
   boilerplate, but do not erase qualifications, table relationships, or
   identifiers that change the meaning.
4. **Make updates repeatable.** Use stable IDs and content fingerprints to
   identify unchanged, changed, new, and deleted sources. Make retries
   idempotent and remove stale chunks when a source is replaced or withdrawn.
5. **Track extraction outcomes.** Record parser version, source version,
   failures, and basic quality checks such as empty output or a large change
   in extracted length. Send failed items to a retry or review path instead
   of silently publishing partial data.

Keeping source files separate from parsed text and indexed chunks makes it
possible to correct parser behavior and rebuild derived data without fetching
the originals again. Apply retention and deletion rules to all derived copies,
including embeddings, caches, and logs.

Chunking strategy
-----------------

Chunking determines what a retriever can return as one evidence unit. A chunk
that is too small can lose definitions or surrounding qualifications; one
that is too large can dilute relevance and consume the prompt budget. There is
no universally best size or overlap.

For the comprehensive guide on text splitting—covering token vs. character traps,
sliding window overlap, recursive delimiter cascades, semantic breakpoint detection,
parent document retrieval, and hallucination prevention—see :doc:`chunking_strategies`.

Common approaches include:

.. list-table:: Chunking approaches
   :header-rows: 1
   :widths: 20 38 42

   * - Approach
     - Useful when
     - Trade-off
   * - Fixed-size
     - Content is relatively uniform and a simple baseline is needed.
     - Boundaries can split sentences, sections, tables, or code blocks.
   * - Structure-aware
     - Documents have meaningful headings, paragraphs, pages, or records.
     - Requires reliable parsing and format-specific rules.
   * - Semantic
     - Topic shifts matter more than uniform chunk length.
     - Adds processing complexity and still needs size limits.
   * - Parent and child
     - Small passages help matching, but a larger section is needed to answer.
     - Requires storing links between retrieved passages and parent context.
   * - Sentence window
     - A precise sentence can locate a fact while adjacent sentences explain it.
     - The retrieval unit and context returned to the model are different.

Preserve document ID, heading path, and neighboring chunk relationships so
context can be expanded after a good match. Tune chunk length, overlap, and
returned context on representative questions. Compare retrieval and answer
quality as well as index size, latency, and prompt cost; do not adopt a token
count from an example as a production default.

.. _rag-embedding-lifecycle:

Embedding and index lifecycle
-----------------------------

.. figure:: assets/rag-offline-ingestion-pipeline.svg
   :alt: Detailed four-stage offline ingestion pipeline showing document extraction, chunking with overlap, dense neural encoding, L2 normalization, and vector database index construction.
   :align: center
   :width: 100%
   :class: topic-infographic

   The offline ingestion pipeline transforms heterogeneous raw documents into L2-normalized dense embeddings in a vector index.

An embedding model maps text to continuous dense vectors used for similarity search. Use a
compatible model and configuration for document and query embeddings, as
described in :doc:`../vector_database/index`. Select a model based on the corpus,
language coverage, retrieval evaluation, service constraints, and the
operational requirements of the application (e.g., ``all-MiniLM-L6-v2`` for fast
384-dimensional dense vectors or larger transformer models).

Vector Normalization and Cosine Similarity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When using inner product indexes (such as FAISS ``IndexFlatIP``), vectors must
be L2-normalized before insertion:

.. math::

   \mathbf{v}_{\text{norm}} = \frac{\mathbf{v}}{\|\mathbf{v}\|_2} = \frac{\mathbf{v}}{\sqrt{\sum_{i=1}^d v_i^2}}

Because the Euclidean magnitude of both query :math:`\mathbf{q}` and document :math:`\mathbf{d}`
equals :math:`1.0`, their dot product mathematically equals cosine similarity:

.. math::

   \cos(\mathbf{q}, \mathbf{d}) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\|_2 \|\mathbf{d}\|_2} = \mathbf{q} \cdot \mathbf{d}

This projection enables hardware vector engines (AVX-512, NEON, CUDA) to evaluate
cosine similarity via fast matrix multiplication without per-query square root
calculations.

Record the embedding model and configuration, vector dimensions, text
preprocessing version, and index version with each published index. Cache
embeddings for unchanged content using a key that includes the content
fingerprint and embedding configuration. If that configuration changes,
create and evaluate a compatible index version, then migrate traffic and
retire the old index according to a rollback plan. Do not compare vectors
from incompatible embedding spaces.

Related Topics
--------------

* :doc:`data_cleaning` covers upstream extraction, sanitization, boilerplate removal, structure preservation, deduplication, and quality validation.
* :doc:`retrieval_and_generation` covers two-stage retrieval (bi-encoders and cross-encoders) and prompt context formatting.
* :doc:`llm_gateway` covers centralized LLM gateway caching, query deduplication, model routing, and cost telemetry.
* :doc:`../vector_database/index` covers vector similarity metrics and indexing algorithms (HNSW, IVF).
