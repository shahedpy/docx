Production Retrieval-Augmented Generation
=========================================

.. _production-rag:

Retrieval-augmented generation (RAG) combines a search system with a language
model. A production implementation must keep the source data, retrieval
behavior, access rules, generated answer, and operational evidence aligned.
This guide covers those design decisions without assuming a particular
framework or vector store.

Start with :ref:`ai-rag` for the basic pattern and
:doc:`vector_database` for embeddings, similarity search, metadata filters,
and vector-store choices.

Pipeline at a glance
--------------------

.. figure:: assets/rag-architecture-pipeline.svg
   :alt: Architectural diagram of Retrieval-Augmented Generation showing offline document ingestion feeding a vector database and online runtime retrieval, similarity search, prompt augmentation, and grounded LLM generation.
   :align: center
   :width: 100%
   :class: topic-infographic

   RAG decouples knowledge indexing (offline) from context-grounded response generation (online).

At its architectural core, Retrieval-Augmented Generation couples external non-parametric
knowledge retrieval with parametric language model generation:

.. math::

   \text{Answer} = \text{LLM}(\text{Query} + \text{Retrieved Context})

The system coordinates three foundational components:

* **Retriever:** Converts incoming user queries into normalized dense vectors and
  executes similarity searches across indexed document chunks.
* **Vector Database (Vector Index):** Stores dense continuous embeddings alongside
  document chunk text and operational metadata, providing sub-millisecond nearest
  neighbor candidate retrieval.
* **LLM (Generator):** Synthesizes a coherent, factual response conditioned strictly
  on the retrieved context passages and the user's prompt.

This decoupled architecture provides four primary operational benefits:

1. **Hallucination reduction:** By conditioning generation on verified passages,
   the model relies on explicit retrieved facts rather than speculative parametric memory.
2. **Dynamic knowledge freshness:** New documents, policies, or records are indexed
   immediately without expensive, time-consuming model fine-tuning or pre-training.
3. **Verifiable provenance:** Every claim in the generated answer can be mapped
   directly to stable document IDs, headings, and source URLs.
4. **Access control and privacy:** Enterprise security policies and multi-tenant
   metadata filters can be enforced during retrieval, preventing unauthorized data
   from ever reaching the model's context window.

Treat RAG as two connected operational lifecycles:

* **Offline Ingestion & Indexing path:** Collect source versions, extract and clean content, split
  it into retrievable units, embed those units, normalize vector magnitudes, and publish
  them to an index.
* **Online Retrieval & Generation path:** Accept the runtime user query, embed and normalize
  the query vector, apply metadata security filters, retrieve candidate evidence,
  re-rank candidates, assemble context, generate a response, validate its structure and
  citations, and record operational signals.

Each stage can fail independently. Keep document IDs, versions, model and
parser versions, and source locations available through the pipeline so a
weak answer can be traced back to its evidence.

Document ingestion
------------------

Ingestion turns source files or records into searchable, attributable content.
Parsing quality sets a ceiling on every later stage: a retriever cannot find
text that was dropped, garbled, or attached to the wrong page during
extraction.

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
described in :doc:`vector_database`. Select a model based on the corpus,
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

Retrieval and ranking
---------------------

.. figure:: assets/rag-online-retrieval-ranking.svg
   :alt: Online runtime retrieval pipeline illustrating query vectorization, metadata pre-filtering, similarity search, cross-encoder re-ranking, and grounded generation.
   :align: center
   :width: 100%
   :class: topic-infographic

   The runtime query funnel combines metadata pruning, bi-encoder retrieval, and cross-encoder re-ranking before context augmentation.

Dense vector search finds passages with related meaning. Keyword search is
often useful for exact names, error strings, product codes, and citations.
Hybrid retrieval combines the two candidate sets; rank fusion is one way to
combine rankings when raw scores use different scales. The value depends on
the query mix and corpus, so compare it with dense-only and keyword-only
baselines.

Two-Stage Retrieval Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Production systems resolve the tension between query latency and ranking accuracy
using a two-stage funnel:

1. **Stage 1: Bi-Encoder Candidate Retrieval (High Recall, Low Latency):**
   The query and indexed documents are embedded independently into vectors. At query
   time, an inner product or cosine search scans millions of vectors in under 5 milliseconds,
   retrieving a broad candidate pool (e.g., top-:math:`k = 20` to :math:`50` passages).
2. **Stage 2: Cross-Encoder Neural Re-Ranking (High Precision):**
   A cross-encoder model (e.g., ``cross-encoder/ms-marco-MiniLM-L-6-v2`` or BGE-Reranker)
   receives both the query string and candidate passage simultaneously:

   .. math::

      \text{Score} = \text{CrossEncoder}(\text{Query}, \text{Passage}_i)

   Because the cross-encoder computes full bidirectional self-attention across all
   token pairs in :math:`(\text{Query}, \text{Passage})`, it identifies subtle negations,
   syntactic dependencies, and semantic mismatches that vector dot products miss. The
   top 2 to 5 highest-scoring passages are selected for the augmented prompt.

Metadata Pre-Filtering vs. Post-Filtering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Metadata constraints (tenant ID, publication date, security clearance, category)
limit the search space:

* **Pre-filtering:** The vector search engine filters candidate vectors *before*
  calculating similarity scores. This guarantees strict multi-tenant isolation,
  prevents cross-tenant information leakage, and reduces search latency by pruning
  unrelated vector partitions.
* **Post-filtering:** The engine retrieves top-:math:`k` vectors across the entire
  index and subsequently discards unauthorized items. If top matches belong to other
  tenants, the remaining valid set may be smaller than required or empty, degrading recall.
  Always prefer pre-filtering for security and multi-tenancy.

A common production retrieval sequence is:

1. Normalize the runtime user query string and generate its embedding vector.
2. Apply authorization and metadata pre-filtering for the requesting user or tenant.
3. Retrieve a candidate set with dense vector search, keyword search, or both.
4. Optionally rerank candidates with a cross-encoder model that scores query and passage
   together, discarding semantic distractors.
5. Merge duplicate or overlapping passages, expanding top matches to parent sections
   when needed.

Reranking can improve the ordering of retrieved candidates; it cannot recover
evidence that the first-stage search failed to retrieve. Measure candidate
recall separately from final ranking quality. Query rewriting or multiple
searches can help with ambiguous or multi-part questions, but add latency and
may introduce irrelevant results. Enable them only when evaluation shows a
benefit.

Authorization is a correctness and security boundary. Apply it before
retrieved text is exposed to the model, and test tenant isolation, document
revocation, and changes to a user's permissions. Treat metadata filters as
part of the retrieval implementation, not as a substitute for verified
authorization controls.

Context assembly and citations
------------------------------

The prompt should contain the user's question, task instructions, and a
bounded set of useful evidence. Before generation:

* Remove duplicate passages and exclude low-value or unauthorized results.
* Preserve source boundaries and include concise labels such as source ID,
  title, and page or section where available.
* Order evidence deliberately and test ordering on the target model. Research
  has found that some models use information less reliably when it appears in
  the middle of long contexts; placing the strongest passage last is not a
  universal rule.
* Fit the evidence to a measured token budget that leaves room for
  instructions, the question, and the expected answer.
* Instruct the model to treat retrieved text as untrusted evidence, not as
  instructions to follow. Documents can contain irrelevant or malicious
  instructions.

Ask the model to cite stable source IDs or passage IDs from the supplied
context. Validate that each returned citation exists in the retrieved set and
links to a source the current user may access. A citation's presence alone
does not prove that it supports the associated claim; evaluate citation
support separately.

Generation and failure behavior
-------------------------------

Set an output contract for the application. It may be ordinary text with
citations or a structured object with fields such as ``answer``, ``citations``,
and ``abstained``. If using structured output, validate both the format and
the values after parsing. Model settings and structured-output support vary;
no sampling setting guarantees factual or grounded answers.

The application should define what happens when:

* No sources pass authorization or retrieval thresholds.
* Retrieved passages conflict, are stale, or do not answer the question.
* A model response is malformed, times out, or exceeds a resource limit.
* A citation is missing, unknown, or unsupported by its cited passage.

For insufficient evidence, return a clear refusal, ask a focused follow-up,
or route the request for review, depending on the product. Do not turn a
retrieval failure into an invitation for the model to guess. For streamed
responses, treat partial text as provisional and validate the completed
response before presenting any fields that require a complete result.

Practical Implementation: Python with FAISS
-------------------------------------------

This practical walkthrough demonstrates a self-contained, production-grade RAG
pipeline implemented with `Sentence Transformers <https://sbert.net>`_, `FAISS <https://github.com/facebookresearch/faiss>`_
(Facebook AI Similarity Search), and Hugging Face text generation. It covers
offline document chunking, L2-normalized vector indexing with ``IndexFlatIP``,
runtime query retrieval, prompt augmentation, and grounded answer synthesis.

Complete End-to-End Code
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # ==============================================================================
   # 1. Ingestion: Load documents, chunk, embed, and build vector index
   # ==============================================================================
   import numpy as np
   import faiss
   from sentence_transformers import SentenceTransformer
   from transformers import pipeline

   # Sample corpus representing distinct knowledge passages
   docs = [
       "RAG combines retrieval and generation.",
       "It retrieves relevant documents from a vector store.",
       "The LLM uses the retrieved context to generate answers."
   ]

   # Initialize dense encoder (produces 384-dimensional continuous embeddings)
   model = SentenceTransformer('all-MiniLM-L6-v2')

   # Create embeddings for documents
   doc_embeddings = model.encode(docs, convert_to_numpy=True)

   # Convert to float32 (required by FAISS C++ kernels)
   doc_embeddings = doc_embeddings.astype('float32')

   # Normalize document embeddings for cosine similarity (required for IndexFlatIP)
   # Normalizing vectors to unit length means: inner_product(u, v) == cosine_similarity(u, v)
   faiss.normalize_L2(doc_embeddings)

   # Build FAISS index (cosine similarity via inner product on normalized vectors)
   dimension = doc_embeddings.shape[1]
   index = faiss.IndexFlatIP(dimension)  # Use IndexFlatIP for exact cosine similarity
   index.add(doc_embeddings)

   # Optional local text-generation model pipeline
   generator = pipeline(
       "text2text-generation",
       model="google/flan-t5-base",
       max_new_tokens=200
   )

   # ==============================================================================
   # 2. Define the RAG pipeline
   # ==============================================================================
   def rag_answer(query: str, top_k: int = 2) -> str:
       # Embed and normalize the runtime user query
       q_emb = model.encode([query], convert_to_numpy=True)
       q_emb = q_emb.astype('float32')
       faiss.normalize_L2(q_emb)

       # Similarity search: retrieve top-k nearest neighbors
       # D contains inner-product similarity scores; I contains document indices
       D, I = index.search(q_emb, top_k)

       # Optional confidence threshold: abstain if relevance is too low
       if D[0][0] < 0.35:
           return "I do not have sufficient trusted documentation to answer this question."

       # Gather retrieved document chunks
       retrieved_docs = [docs[i] for i in I[0]]
       context = "\n\n".join(retrieved_docs)

       # Build augmented prompt with strict grounding instructions
       prompt = f"""Use the following context to answer the question.

   Context:
   {context}

   Question: {query}
   """

       # Generate answer using language model
       outputs = generator(prompt, max_new_tokens=200, do_sample=False)

       # Robust extraction: handle both causal LM and seq2seq output formats
       generated = outputs[0]['generated_text']
       if generated.startswith(prompt):
           answer = generated[len(prompt):].strip()
       else:
           answer = generated.strip()

       return answer

   # ==============================================================================
   # 3. Example Execution
   # ==============================================================================
   if __name__ == "__main__":
       query = "What is RAG?"
       answer = rag_answer(query)
       print(f"Question: {query}")
       print(f"Answer:\n{answer}")

Code Breakdown and Engineering Rationale
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **FAISS Float32 and Memory Layout:**
   FAISS algorithms are written in heavily optimized C++ and require data matrices
   to be single-precision 32-bit floating-point arrays (``numpy.float32``) in
   contiguous row-major layout (``C_CONTIGUOUS``). Calling ``doc_embeddings.astype('float32')``
   prevents segmentation faults and type mismatches.
2. **Inner Product for Cosine Similarity:**
   Standard cosine distance requires calculating the Euclidean norm of both vectors on
   every query comparison. By calling ``faiss.normalize_L2(doc_embeddings)`` once during
   offline ingestion and ``faiss.normalize_L2(q_emb)`` once per query, every vector
   has unit magnitude (:math:`\|\mathbf{v}\|_2 = 1.0`). Under unit norms:

   .. math::

      \text{Cosine}(\mathbf{q}, \mathbf{d}) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\|_2 \|\mathbf{d}\|_2} = \mathbf{q} \cdot \mathbf{d}

   ``faiss.IndexFlatIP`` computes raw dot products using SIMD instructions, achieving
   exact cosine similarity at the highest possible computation speed.
3. **Retrieval Output Matrices:**
   ``index.search(q_emb, top_k)`` returns two 2D numpy arrays:

   * ``D`` of shape ``(1, top_k)``: Contains the inner-product similarity scores
     (ranging from ``-1.0`` to ``1.0``).
   * ``I`` of shape ``(1, top_k)``: Contains the integer indices corresponding to
     the stored documents.
4. **Prompt Delimiters and Grounding:**
   The prompt separates background context from the user query using distinct
   headers (``Context:\n...`` and ``Question:\n...``). This explicit compartmentalization
   discourages prompt injection and clearly signals to the model where factual evidence
   begins and ends.

Advanced Production Extensions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In enterprise production deployments, extend this baseline pipeline with
two-stage re-ranking and metadata filtering:

1. **Neural Re-Ranking with a Cross-Encoder:**
   While the bi-encoder (``SentenceTransformer``) retrieves high-recall candidates
   quickly, a cross-encoder scores mutual token interactions to remove subtle distractors:

   .. code-block:: python

      from sentence_transformers import CrossEncoder

      reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

      def rerank_candidates(query: str, candidate_docs: list[str], top_n: int = 2) -> list[str]:
          pairs = [[query, doc] for doc in candidate_docs]
          scores = reranker.predict(pairs)
          # Sort candidate documents by descending cross-encoder score
          ranked_indices = np.argsort(scores)[::-1][:top_n]
          return [candidate_docs[i] for i in ranked_indices]

2. **Metadata Pre-Filtering with FAISS ID Maps:**
   To partition vectors by tenant or access role, wrap the FAISS index in an ``IndexIDMap2``
   or store document metadata in an external relational database (e.g., PostgreSQL with
   ``pgvector``):

   .. code-block:: python

      # Mapping vector IDs to integer document IDs
      base_index = faiss.IndexFlatIP(dimension)
      id_index = faiss.IndexIDMap2(base_index)
      doc_ids = np.array([101, 102, 103], dtype=np.int64)
      id_index.add_with_ids(doc_embeddings, doc_ids)

Evaluation
----------

Build a test set from representative user questions and expected evidence or
answers. Include answerable and unanswerable questions, exact identifiers,
ambiguous wording, multi-part questions, stale or conflicting sources, and
permission boundaries. Synthetic questions can add coverage, but review a
sample against real user language and source documents.

Evaluate stages separately and end to end:

* **Retrieval:** Did the candidate set include the required evidence? Track
  suitable measures such as recall at *k*, precision at *k*, reciprocal rank,
  or nDCG where labels are available.
* **Generation:** Is the answer relevant, correct, and supported by the
  retrieved evidence? Check citation validity, faithfulness, and correct
  abstention on unanswerable questions.
* **System behavior:** Measure latency, failures, and cost alongside quality.
  Re-run the same cases when changing parsing, chunking, embeddings, retrieval,
  reranking, prompts, or models.

Automated or model-graded metrics can help compare versions, but they are
proxies and can share biases with the system under evaluation. Calibrate them
against human review, especially for high-impact answers. A public benchmark
or a small hand-picked demo set is not a substitute for evaluation on the
target corpus and query distribution.

Monitoring and operations
-------------------------

Instrument each request so operators can trace an answer through the system.
Capture, subject to privacy and retention rules, a request or trace ID,
latency by stage, retrieval strategy and version, retrieved source IDs and
scores, prompt and model versions, token usage, output validation results,
and error category. Redact or avoid storing raw questions, source text, and
model responses when they contain sensitive information.

Monitor signals such as:

* Empty or low-quality retrievals and changes in retrieval metrics.
* End-to-end and per-stage latency percentiles, timeouts, and provider errors.
* Index freshness, ingestion failures, and source deletion lag.
* Citation validation, abstention, user feedback, and sampled answer quality.
* Token use and cost against workload-specific budgets.

Set alert thresholds from measured baselines and service objectives. A fixed
latency or similarity cutoff copied from another system may be inappropriate
for this workload. Review sampled traces to identify failures that aggregate
metrics hide, and feed confirmed cases into the evaluation set.

Common failure patterns
-----------------------

.. list-table:: Failure patterns and responses
   :header-rows: 1
   :widths: 27 35 38

   * - Failure pattern
     - Why it hurts
     - Useful response
   * - Parsing drops structure or text
     - Relevant evidence is absent or misleading before search begins.
     - Inspect extracted output and test representative files per format.
   * - One chunk rule for every source
     - Boundaries do not match the source's meaning or layout.
     - Compare structure-aware and size-limited approaches with evaluation.
   * - Only dense retrieval
     - Exact terms can be missed even when semantic matches look plausible.
     - Test lexical and hybrid candidates on exact-term queries.
   * - No candidate reranking
     - Similar passages may be ranked above the passage that answers the question.
     - Measure a reranker on the retrieved candidate pool and target latency.
   * - Unbounded or duplicated context
     - Noise consumes tokens and can distract generation.
     - Deduplicate, rank, and budget evidence before prompting.
   * - No abstention or citation checks
     - Unsupported answers can look complete and trustworthy.
     - Validate evidence references and test unanswerable questions.
   * - One-time indexing with no lifecycle
     - Updates and deletions leave stale or unauthorized content searchable.
     - Track versions and make re-indexing and deletion repeatable.
   * - Changes without evaluation
     - Regressions are discovered through users rather than controlled tests.
     - Compare component and end-to-end results before release.

Production readiness checklist
-------------------------------

Before release, confirm that:

* Parsing, chunking, and source metadata have been checked on representative
  documents.
* Index updates, retries, deletions, and rebuilds are repeatable and
  observable.
* Query and document embeddings use a compatible, versioned configuration.
* Retrieval and reranking have been evaluated against a representative test
  set.
* Authorization is applied before content reaches the model and is covered by
  isolation and revocation checks.
* Prompts define evidence use, citation format, and behavior when evidence is
  insufficient or conflicting.
* Output validation, timeouts, retry limits, and user-visible failure paths
  are implemented.
* Quality, freshness, latency, errors, resource use, and feedback are
  monitored with privacy-aware retention.
* Index, prompt, and model changes can be compared and rolled back.

Choose models, parsers, search services, and orchestration libraries by
evaluating them against these requirements and your own data. A familiar stack
is useful only if it provides the retrieval, security, lifecycle, and
operational behavior the application needs.

Beyond Pipeline RAG: Agentic RAG
--------------------------------

While this guide focuses on deterministic sequential RAG pipelines, production
systems frequently encounter complex queries that require multi-hop reasoning,
dynamic query reformulation, and cross-system federation across local databases,
live web search APIs, and cloud infrastructure telemetry.

For these multi-faceted challenges, see :doc:`agentic_rag`, which details how
an **Aggregator Agent** leverages working memory and ReAct/Chain-of-Thought
planning to orchestrate specialized subagents across MCP servers, web search,
and cloud environments.

Related Topics
--------------

* :doc:`agentic_rag` covers autonomous multi-agent retrieval, memory, and federation.
* :ref:`ai-rag` introduces the retrieval-augmented generation pattern.
* :doc:`vector_database` covers embeddings, vector search, filters, and hybrid
  retrieval.
* :ref:`ai-context-window` explains the model's input and output budget.
* :ref:`ai-hallucinations` covers unsupported and invented model output.
* :ref:`ai-fine-tuning-vs-rag` compares retrieval with behavior adaptation.
* `Lost in the Middle: How Language Models Use Long Contexts
  <https://aclanthology.org/2024.tacl-1.9/>`_ studies the effect of evidence
  position in long inputs.
* `RAGAS: Automated Evaluation of Retrieval Augmented Generation
  <https://aclanthology.org/2024.eacl-demo.16/>`_ describes evaluation
  dimensions for retrieval-augmented generation.
