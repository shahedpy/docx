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

Treat RAG as two connected paths:

* **Indexing path:** collect source versions, extract and clean content, split
  it into retrievable units, embed those units, and publish them to an index.
* **Question path:** authorize the request, retrieve candidate evidence, rank
  and assemble context, generate a response, validate its structure and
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

An embedding model maps text to vectors used for similarity search. Use a
compatible model and configuration for document and query embeddings, as
described in :doc:`vector_database`. Select a model based on the corpus,
language coverage, retrieval evaluation, service constraints, and the
operational requirements of the application.

Record the embedding model and configuration, vector dimensions, text
preprocessing version, and index version with each published index. Cache
embeddings for unchanged content using a key that includes the content
fingerprint and embedding configuration. If that configuration changes,
create and evaluate a compatible index version, then migrate traffic and
retire the old index according to a rollback plan. Do not compare vectors
from incompatible embedding spaces.

Retrieval and ranking
---------------------

Dense vector search finds passages with related meaning. Keyword search is
often useful for exact names, error strings, product codes, and citations.
Hybrid retrieval combines the two candidate sets; rank fusion is one way to
combine rankings when raw scores use different scales. The value depends on
the query mix and corpus, so compare it with dense-only and keyword-only
baselines.

A common retrieval sequence is:

1. Apply authorization and metadata constraints for the requesting user or
   tenant.
2. Retrieve a candidate set with dense search, keyword search, or both.
3. Merge duplicate or overlapping passages and optionally expand a match to
   its parent section or neighboring context.
4. Optionally rerank candidates with a model that scores a query and passage
   together, then select a small set for context assembly.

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
