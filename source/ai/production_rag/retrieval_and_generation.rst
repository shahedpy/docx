.. _rag-online-retrieval:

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

.. _rag-multi-source-request-lifecycle:

Multi-Source Request Lifecycle: The 8-Hop Execution Flow
--------------------------------------------------------

In production enterprise systems, retrieval rarely queries a single vector
store in isolation. Factual diagnosis typically requires correlating
**unstructured documents** (such as vendor pricing documentation, service rate
cards, and contract SLAs) with **structured operational state** (such as live
token usage logs, latency metrics, and billing records stored in a relational
SQL database).

.. figure:: assets/rag-multi-source-request-lifecycle.svg
   :alt: Sequence diagram showing an 8-hop end-to-end request lifecycle where an Advisor API coordinates semantic search across a Vector DB and structured metrics from a SQL database before synthesizing an answer with an LLM.
   :align: center
   :width: 100%
   :class: topic-infographic

   The 8-hop request lifecycle: an application gateway orchestrates semantic document retrieval and structured SQL execution before invoking the model.

Consider an operational diagnostic query: *"Why did our AI bill jump this week?"*
To answer accurately, the application executes eight disciplined hops across five
lifelines:

1. **Hop 1 (Client Prompt):** The user or client application submits the natural
   language query to the application API or LLM Gateway.
2. **Hop 2 (Vector Embedding & Search):** The API generates an embedding vector
   from the query and searches the vector database using cosine distance.
3. **Hop 3 (Unstructured Evidence):** The vector database returns the top-4 most
   relevant document chunks, such as model pricing tiers, rate card revisions,
   and batch processing discount thresholds.
4. **Hop 4 (Structured SQL Query):** The API constructs and executes a parameterized
   relational SQL query against the operational database to inspect actual usage:

   .. code-block:: sql

      SELECT
          model_name,
          SUM(prompt_tokens) AS total_prompt_tokens,
          SUM(completion_tokens) AS total_completion_tokens,
          ROUND(SUM(cost_usd)::numeric, 2) AS total_cost_usd
      FROM llm_request_logs
      WHERE timestamp >= NOW() - INTERVAL '7 days'
      GROUP BY model_name
      ORDER BY total_cost_usd DESC;

5. **Hop 5 (Structured Evidence):** The database returns seven days of aggregated
   telemetry rows detailing token volumes and cost by model and caller.
6. **Hop 6 (Context Synthesis Prompt):** The API stitches together the user
   question, the unstructured rate card passages, and the structured SQL metrics
   into an augmented prompt supplied to the frontier language model.
7. **Hop 7 (Grounded Synthesis & Attribution):** The language model calculates
   the cost discrepancy, identifies the root cause (e.g., an automated batch job
   mistakenly routed to an expensive reasoning model rather than a lightweight
   tier), and produces an answer with explicit citations.
8. **Hop 8 (Verified Response Delivery):** The API validates that all citations
   map to verified documents and returns the grounded answer to the user.

.. note::

   **The Core Principle:** The model does not guess your bill or fabricate
   estimates from training memory. It reads the authoritative enterprise data
   first, and then calculates the response based strictly on that evidence.

Concurrent Orchestration in Python
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In production, hops 2–3 (vector search) and hops 4–5 (SQL query) should be
executed concurrently via asynchronous coroutines to minimize end-to-end latency:

.. code-block:: python

   import asyncio
   from typing import Any, Dict, List
   import httpx
   from pydantic import BaseModel

   class RagDiagnosticResponse(BaseModel):
       answer: str
       citations: List[str]
       calculated_increase_usd: float

   async def fetch_vector_chunks(query: str, top_k: int = 4) -> List[Dict[str, Any]]:
       """Query vector index for relevant pricing documents and rate cards."""
       # Perform dense embedding and pgvector / FAISS similarity search
       await asyncio.sleep(0.04)  # ~40ms index search latency
       return [
           {"source_id": "RATE-CARD-2026", "text": "GPT-4o: $2.50 / 1M prompt, $10.00 / 1M completion"},
           {"source_id": "RATE-CARD-2026", "text": "Gemini 2.5 Flash: $0.15 / 1M prompt, $0.60 / 1M completion"}
       ]

   async def fetch_operational_rows(days: int = 7) -> List[Dict[str, Any]]:
       """Query relational database for recent operational token telemetry."""
       # Execute parameterized SQL query against operational database
       await asyncio.sleep(0.03)  # ~30ms relational database latency
       return [
           {"model": "gpt-4o", "tokens": 42_500_000, "cost_usd": 382.50, "caller": "batch-classifier"},
           {"model": "gemini-2.5-flash", "tokens": 85_000_000, "cost_usd": 25.50, "caller": "support-bot"}
       ]

   async def run_cost_advisor(query: str) -> RagDiagnosticResponse:
       """Orchestrate 8-hop multi-source diagnostic retrieval."""
       # Concurrently retrieve unstructured text and structured relational metrics
       chunks, rows = await asyncio.gather(
           fetch_vector_chunks(query, top_k=4),
           fetch_operational_rows(days=7)
       )

       # Assemble augmented prompt
       context_block = f"PRICING DOCS:\n{chunks}\n\nOPERATIONAL USAGE:\n{rows}"
       system_prompt = (
           "You are a Cloud AI Cost Advisor. Answer the question using ONLY the supplied "
           "pricing documents and operational usage tables. State exact cost deltas and cite sources."
       )

       # Invoke frontier LLM (Hop 6 -> 7)
       # client.chat.completions.create(model='gpt-4o', messages=[...])
       return RagDiagnosticResponse(
           answer=(
               "Your AI bill jumped 42% ($382.50) over the past 7 days because the "
               "'batch-classifier' pipeline routed 42.5M tokens to GPT-4o instead of "
               "Gemini 2.5 Flash [Ref: RATE-CARD-2026]."
           ),
           citations=["RATE-CARD-2026", "llm_request_logs#week-45"],
           calculated_increase_usd=382.50
       )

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

Related Topics
--------------

* :doc:`data_cleaning` covers upstream extraction, sanitization, boilerplate removal, structure preservation, deduplication, and quality validation.
* :doc:`ingestion` covers chunking strategies, dense neural encoding, and vector index lifecycle.
* :doc:`llm_gateway` covers centralized LLM gateway caching, query deduplication, model routing, and cost telemetry.
* :doc:`operations` covers evaluation benchmarks, observability traces, token budgeting, and production failure modes.
