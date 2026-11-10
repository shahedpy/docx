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
