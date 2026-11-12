RAG Retrieval, Context, and Generation
======================================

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
   time, an inner product or cosine search retrieves a candidate pool. Latency
   depends on index size, hardware, filtering, and configuration; measure it on
   the expected workload.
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

* **Pre-filtering:** Apply the user's authorization scope before or within
  retrieval when the search system supports it. This can reduce unauthorized
  candidates and improve recall under filters, but correctness depends on the
  implementation and must be tested.
* **Post-filtering:** The engine retrieves top-:math:`k` vectors across the entire
  index and subsequently discards unauthorized items. If top matches belong to other
  tenants, the remaining valid set may be smaller than required or empty, degrading recall.
  Do not rely on post-filtering if unauthorized text could be returned to or
  processed by the model. Enforce authorization in a trusted application or
  data layer.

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
the values after parsing (see :ref:`ai-structured-outputs`). Model settings and
structured-output support vary; no sampling setting guarantees factual or
grounded answers.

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
