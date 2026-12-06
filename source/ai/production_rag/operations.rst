.. _rag-operations:

Evaluate and Operate a RAG System
=================================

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

.. _rag-evaluation-metrics:

Quantitative Evaluation Metrics and RAGAS
-----------------------------------------

.. figure:: assets/rag-evaluation-triad-and-ragas.svg
   :alt: Diagram illustrating the RAG Triad relationships connecting Query, Retrieved Context, and Generated Answer across Context Precision, Context Recall, Faithfulness, and Answer Relevancy alongside retrieval ranking metrics Recall@k, MRR, and NDCG.
   :align: center
   :width: 100%
   :class: topic-infographic

   The RAG Triad and RAGAS framework isolate retrieval quality (Context Precision and Recall) from generation quality (Faithfulness and Answer Relevancy).

Retrieval Ranking Metrics
~~~~~~~~~~~~~~~~~~~~~~~~~

Evaluate the retriever independently of the generator using labeled query-to-chunk
pairs (see also deterministic Python checks in :doc:`data_cleaning`):

* **Recall@k:** Fraction of all ground-truth relevant chunks captured inside the
  top-:math:`k` retrieved candidates:

  .. math::

     \text{Recall@}k = \frac{|\text{Relevant} \cap \text{Retrieved}_{@k}|}{|\text{Relevant}|}

* **Hit Rate@k:** Binary indicator of whether at least one relevant chunk
  appears in the top-:math:`k` results.
* **Mean Reciprocal Rank (MRR):** Measures how high the **first** relevant chunk
  appears in the ranking:

  .. math::

     \text{MRR} = \frac{1}{|Q|} \sum_{q=1}^{|Q|} \frac{1}{\text{rank}_q}

* **Normalized Discounted Cumulative Gain (NDCG@k):** Accounts for **graded
  relevance** (e.g., partial vs. exact match) and penalizes relevant passages
  pushed lower down the candidate list via a logarithmic position discount:

  .. math::

     \text{DCG@}k = \sum_{i=1}^{k} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}, \qquad \text{NDCG@}k = \frac{\text{DCG@}k}{\text{IDCG@}k}

  where :math:`\text{IDCG@}k` is the maximum possible DCG achieved by ideal ordering.

The RAG Triad and RAGAS Framework
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**RAGAS (Retrieval Augmented Generation Assessment)** operationalizes evaluation
across four core triad metrics using automated LLM-as-a-judge decompositions
(cross-reference :doc:`../evaluation_and_observability` for bias controls):

1. **Context Precision:** Measures signal-to-noise ratio in retrieved rankings—whether
   relevant passages rank **above** irrelevant chunks:

   .. math::

      \text{Context Precision@}K = \frac{\sum_{k=1}^{K} \left( \text{Precision@}k \times v_k \right)}{\text{Total Relevant Items in Top } K}

   where :math:`v_k \in \{0, 1\}` indicates whether rank :math:`k` is relevant.
2. **Context Recall:** Measures whether the retrieved passages contain every
   fact required to support the reference ground-truth answer:

   .. math::

      \text{Context Recall} = \frac{|\text{Ground-Truth Statements Attributed to Context}|}{|\text{Total Ground-Truth Statements}|}

3. **Faithfulness (Groundedness):** Decomposes the generated answer into atomic
   factual claims and checks how many are directly entailed by the retrieved context
   (detecting hallucinations):

   .. math::

      \text{Faithfulness} = \frac{|\text{Generated Claims Supported by Context}|}{|\text{Total Generated Claims}|}

4. **Answer Relevancy:** Evaluates whether the final response actually addresses
   the user's prompt without off-topic filler. RAGAS generates :math:`N` synthetic
   questions reverse-engineered from the generated answer and averages their
   embedding cosine similarity against the original user question.

Building a Golden Evaluation Dataset
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A reliable **golden evaluation dataset** typically starts with 100–300 curated
cases and grows continuously from production traces:

1. **Sample Real Production Queries:** Collect representative user queries across
   frequent patterns, rare edge cases, and exact code/SKU lookups.
2. **Curate Ground-Truth Evidence & Answers:** Have domain experts label the
   authoritative source chunk IDs and concise reference facts for each query.
3. **Generate Controlled Synthetic Variations:** Use LLMs to create paraphrased,
   multi-hop, and comparative test cases directly from source documents, then
   audit a random sample manually.
4. **Add Negative and Adversarial Controls:** Include unanswerable out-of-scope
   questions (expecting explicit refusal), contradictory-policy traps, cross-tenant
   access checks, and indirect prompt-injection payloads.
5. **Version Alongside Code and Index Releases:** Run the golden set on CI/CD
   changes to chunking, embeddings, retrieval filters, or system prompts.

.. _rag-evaluation-runs:

Repeatable Evaluation Runs
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/rag-evaluation-checkpoints.svg
   :alt: Compare labeled evidence with retrieved candidates, then with packed context. Compare the answer's factual claims with the packed evidence.
   :align: center
   :width: 100%
   :class: topic-infographic

   Record evidence at each boundary so a single failed answer can be traced to the stage that lost or misused it.

1. Freeze the evaluation split and corpus snapshot. Store durable evidence
   locators such as document version and section or span so a chunking change
   can be evaluated against the same labels. Include answerable, unanswerable,
   and permission-restricted cases.
2. Run the baseline and candidate on the same cases. Capture ranked evidence
   IDs before and after reranking, the IDs packed into context, and the answer
   with citations. Record index, embedding, prompt, and model versions.
3. Score retrieval, evidence retention, answer correctness, citation support,
   and abstention by case. Compare both aggregate results and slices such as
   exact identifiers, multilingual questions, and multi-document synthesis.
4. Apply release thresholds against the baseline and review changed failures.
   With small slices, report case counts alongside rates. Hold out production
   failures added for future regression checks from the set used for tuning.

If a case fails, rerun with curated evidence under the same generation settings.
A recovery points to retrieval or context assembly. A continued failure points
to the output contract, model behavior, or evidence labels. Confirm the result
with the saved stage outputs before changing a component.

Scaling, Latency, Security, and Privacy
---------------------------------------

.. _rag-latency-cost:

Latency and Cost Optimization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When end-to-end RAG response times or token budgets degrade, optimize stage by
stage (see :doc:`llm_gateway` for detailed caching and routing economics):

* **Cut Retrieval & Network Overhead:** Keep HNSW graphs warm in memory or NVMe
  (DiskANN), run hybrid BM25 + dense vector + SQL fetches concurrently via async
  I/O, and deploy exact SHA-256 + **semantic vector caching** (serving repeat
  queries in milliseconds at zero LLM token cost).
* **Trim Prefill Tokens:** Cap `top_k` after cross-encoder reranking (e.g., 3–6
  passages instead of 20), enable **prompt prefix caching** for static system
  instructions, and use Matryoshka dimension reduction or vector quantization to
  accelerate index scans.
* **Accelerate Generation:** Stream tokens via Server-Sent Events (SSE) for fast
  Time-to-First-Token (TTFT), route simple lookups to lightweight models (e.g.,
  Flash/Haiku/8B tiers), and choose compact cross-encoder rerankers.

Scaling to Millions and Billions of Documents
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

At 10M to 1B+ chunks, brute-force scans and monolithic indexes fail:

* **Partitioning and Sharding:** Partition indexes by ``tenant_id``, workspace,
  or domain collection so queries hit small shards instead of global graphs.
* **Vector Compression:** Apply **Scalar Quantization (SQ8)**, **Product
  Quantization (PQ)**, or **binary quantization** paired with SSD-backed graphs
  (**DiskANN**) to slash DRAM requirements by 4×–32× while recovering exact
  distances via two-phase rescoring (see :doc:`../vector_database/indexing_algorithms`).
* **Decoupled Async Ingestion:** Run parsing, OCR, chunking, and embedding
  workers behind durable message queues with SHA-256 incremental change tracking
  (see :doc:`data_cleaning`) so bulk re-indexing never contends with live query
  SLAs.

Access Control, Prompt Injection, and PII Privacy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Access Control (RBAC / ACLs):** Enforce tenant and role permissions inside the
  retrieval store using pre-filters or isolated collections before chunks leave
  the database—**never** instruct the LLM in a prompt to hide restricted chunks.
  Propagate document revocations immediately.
* **Indirect Prompt Injection:** Retrieved documents are untrusted external data.
  Wrap evidence in strict data delimiters, isolate read-only retrieval from
  state-mutating tool permissions, and validate outputs in application code (see
  :doc:`../ai_engineering_concepts/prompt_injection_security`).
* **PII Handling and Privacy:** Detect and redact or tokenize Personally
  Identifiable Information (SSNs, credit cards, emails, patient IDs) **prior to
  embedding generation** using deterministic rules or NER detectors (such as
  Microsoft Presidio). Dense embeddings are **not** irreversible encryption—vector
  inversion attacks can reconstruct raw phrasing from embeddings. Pair PII
  redaction with zero-data-retention model API agreements and redacted telemetry logs.

.. _rag-monitoring:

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

.. _rag-debugging:

Systematic Answer Debugging Protocol
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When investigating a bad answer in production, isolate the failing pipeline
stage sequentially rather than editing prompts blindly:

1. **Inspect Query & Rewriting:** Confirm whether a conversational follow-up
   rewrite or query expansion distorted user intent or dropped critical identifiers.
2. **Audit Retrieval Recall (Before Reranking):** Check raw dense + BM25 results
   and metadata/RBAC filters. If the authoritative chunk is absent, fix parsing,
   chunk boundaries, metadata tags, or hybrid search weights.
3. **Inspect Reranking & Context Assembly:** Verify whether the cross-encoder
   demoted the key chunk, deduplication dropped a nuance, or token truncation
   pushed vital context out of the prompt window.
4. **Inspect Generation & Grounding:** If the exact right chunk sat inside the
   prompt yet the model failed, check context ordering ("lost in the middle"),
   contradicting chunks, temperature settings, and explicit refusal prompts.
5. **Check Post-Processing & Citations:** Confirm citation ID parsers and output
   schema validators did not alter or drop verified references.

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

Related Topics
--------------

* :doc:`data_cleaning` covers extraction, sanitization, deduplication, and incremental updates.
* :doc:`retrieval_and_generation` covers first-stage retrieval, reranking, prompting, and synthesis chains.
* :doc:`advanced_retrieval` covers query transformations, ColBERT, GraphRAG, and multimodal RAG.
* :doc:`llm_gateway` covers exact and semantic caching, model routing, and token telemetry.
* :doc:`system_design_scenarios` covers end-to-end architecture blueprints and failure mode diagnosis.
