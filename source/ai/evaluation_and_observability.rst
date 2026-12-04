.. _ai-evaluation-and-observability:

AI Evaluation and Observability
===============================

Deploying language models and generative AI systems without systematic evaluation
and real-time telemetry is flying blind. Manually typing two queries into a chat
interface does not prove an application is reliable, secure, or cost-effective.

Production AI engineering requires a continuous quality lifecycle: pre-deployment
automated regression benchmarks, runtime safety guardrails, and granular OpenTelemetry
observability for latency, token consumption, and financial unit economics.

.. figure:: assets/ai-evaluation-observability-loop.svg
   :alt: Diagram illustrating the continuous AI quality lifecycle from pre-deployment LLM-as-a-judge benchmarking and input/output guardrails to real-time OpenTelemetry tracing, latency profiling, and unit cost telemetry.
   :align: center
   :width: 100%
   :class: topic-infographic

   Continuous AI quality combines pre-deployment evaluation gates with runtime safety guardrails and real-time observability.

Overview
--------

Unlike deterministic software where identical inputs always produce identical outputs,
generative models are probabilistic. A prompt change, model version bump, or vector
retrieval tweak can introduce silent regressions, such as:

* **Hallucinations:** Plausible-sounding factual fabrications not grounded in source evidence.
* **Context Bleed:** Unwanted details from unrelated documents leaking into user responses.
* **Format Failures:** Malformed JSON or schema violations that crash downstream API consumers.
* **Latency Degradation:** Spiking Time-to-First-Token (TTFT) and queue congestion.
* **Cost Spikes:** Exponential token growth from bloated conversation histories or runaway loops.

Evaluation Methodologies
------------------------

A production evaluation architecture combines three complementary tiers:

.. list-table:: AI Evaluation Tiers
   :header-rows: 1
   :widths: 25 35 40

   * - Evaluation Tier
     - Mechanism
     - Best Fit & Characteristics
   * - **Deterministic Assertions**
     - Regex matching, JSON Schema validation, exact substring lookups, and Python type checks.
     - Fast (sub-millisecond), zero API cost, runs on every commit in CI/CD.
   * - **Semantic & Similarity Scoring**
     - Cosine similarity between embeddings, BLEU/ROUGE overlap, and Natural Language Inference (NLI).
     - Measures semantic equivalence against curated ground-truth answer datasets.
   * - **LLM-as-a-Judge**
     - Foundation models instructed to score candidate responses against explicit rubrics.
     - Evaluates reasoning depth, tone, groundedness, and multi-step adherence.

.. figure:: assets/ai-evaluation-feedback-and-readiness.svg
   :alt: Curated cases and deterministic or rubric-based evaluation feed a release gate; production traces record latency, cost, and failures; reviewed user feedback informs prompts, controls, and future test cases.
   :align: center
   :width: 100%
   :class: topic-infographic

   Close the loop between offline evaluation, production telemetry, and reviewed user outcomes.

Automated Evaluation Suite with LLM-as-a-Judge
----------------------------------------------

Never evaluate an application by manual inspection. Build automated regression benchmarks
that run against curated golden datasets:

.. code-block:: python

   from dataclasses import dataclass
   from typing import List

   @dataclass
   class EvalCase:
       question: str
       expected_facts: List[str]
       should_refuse: bool

   def evaluate_pipeline(test_suite: List[EvalCase], pipeline_fn) -> float:
       passed = 0
       for case in test_suite:
           response = pipeline_fn(case.question)

           if case.should_refuse:
               # Must refuse when information is absent
               if "not found" in response.lower() or "cannot answer" in response.lower():
                   passed += 1
           else:
               # Must contain all ground-truth facts and cite sources
               facts_present = all(fact.lower() in response.lower() for fact in case.expected_facts)
               has_citation = "[page" in response.lower() or "[doc" in response.lower()
               if facts_present and has_citation:
                   passed += 1

       accuracy_score = (passed / len(test_suite)) * 100
       print(f"[EVALUATION BENCHMARK] Passed: {passed}/{len(test_suite)} ({accuracy_score:.1f}%)")
       return accuracy_score

Designing LLM Judge Rubrics
~~~~~~~~~~~~~~~~~~~~~~~~~~~

When using a model as a judge:

* **Explicit Scoring Scales:** Use a discrete scale with clear anchor definitions for each score.
* **Evidence-Based Scores:** Ask for the score and concise rubric evidence; do not require hidden reasoning traces.
* **Pairwise Comparisons:** When comparing two model versions, present responses side-by-side and swap order to eliminate position bias.
* **Negative Controls:** Include queries that the system must refuse to answer. If the system answers a trick question, the test fails.

Production readiness also includes operational checks: agreed quality and safety
thresholds, latency and cost budgets, a rollback path, and a process for
reviewing user reports before they become prompt changes or evaluation cases.

Hallucination Detection & Content Safety
----------------------------------------

Hallucination detection checks factual overlap between generated output claims and the
retrieved context documents.

1. **Natural Language Inference (NLI):** Classify generated statements as *entailed*,
   *neutral*, or *contradictory* with respect to retrieved context.
2. **Citation Attribution:** Require every factual assertion to cite its source passage
   and verify that the cited snippet contains the claim.
3. **Strict Refusal Fallbacks:** Instruct the model to return an explicit "Information Not Found"
   message whenever evidence is insufficient.
4. **Input/Output Guardrails:** Enforce regex and classification guards to block prompt
   injections, redact Personally Identifiable Information (PII), and filter toxic outputs.

.. _llm-application-release-evaluation:

Evaluating an LLM application release
-------------------------------------

Start with :doc:`language model foundations <llm_foundations>`,
:doc:`Prompt Engineering <prompt_engineering>`, and
:doc:`Production RAG <production_rag/index>` for the model, prompt, and
retrieval mechanics. For a release, compare the candidate with the current
version using the same reviewed tasks. Record the model, prompt, and index
versions with the results so reviewers can reproduce a regression.

.. figure:: assets/llm-release-diagnosis.svg
   :alt: Evaluation checks authorized retrieval, evidence-backed claims, and
         permitted outputs or actions. A failure at each layer points to a
         different component to investigate before promoting the release.
   :align: center
   :width: 100%
   :class: topic-infographic

   Evaluate retrieval, answer quality, and permission checks independently to
   locate the source of a failure.

* **Retrieval.** Check that approved documents enter the index with version
  and access metadata. Measure whether vector or hybrid search returns the
  right passages for the caller and excludes documents outside their access.
* **Generation.** Validate structured output against its schema, then check
  whether the cited passages support the answer. Include cases with stale,
  conflicting, or missing evidence and verify that the application defers
  where appropriate.
* **Application controls.** Validate inputs, minimize personally identifiable
  information (PII) sent to the model, and check tool arguments and caller
  permissions in application code before executing a tool. Require human
  review for consequential actions. See :doc:`Output Reliability
  <ai_engineering_concepts/output_reliability>` and
  :doc:`Function Calling <agent_protocols/function_calling>`.

For a limited rollout, track task completion, unsupported answers,
deferrals, tail latency, and cost per completed task. Route sensitive or
ambiguous cases to a reviewer. Use recurring production failures to expand
the evaluation set, after removing sensitive content.

AI Observability & APM
----------------------

Real-time telemetry provides visibility into live user traffic, failure modes, and operating expenses.

Distributed Tracing with OpenTelemetry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instrument every request with nested OpenTelemetry spans:

* **Root Span:** Overall HTTP request lifecycle (latency, caller ID, response status).
* **Child Span 1 (Retrieval):** Vector embedding generation, vector database search latency, and top-k scores.
* **Child Span 2 (Inference):** Downstream model provider invocation, TTFT, completion duration, and token counts.
* **Child Span 3 (Tool Execution):** External API or database queries executed during agent loops.

For an agent run, correlate spans with a run ID, model and prompt versions,
tool names, validated arguments, observations, state transitions, and the final
outcome. Record concise decision summaries when useful; avoid treating hidden
reasoning traces as operational logs. Redact credentials and sensitive user
data before exporting telemetry.

Key Production Metrics
~~~~~~~~~~~~~~~~~~~~~~

* **Time-to-First-Token (TTFT):** Measures streaming responsiveness. High TTFT indicates provider congestion or slow prompt processing.
* **Tokens per Second (TPS):** Measures generation throughput across active concurrent users.
* **Cost Attribution:** Tracks dollar spend per team, feature, and model tier using provider rate cards.
* **Cache Hit Rate:** Measures the percentage of requests served by exact match or semantic caches without invoking external models.

Resilient Service Operations
----------------------------

External model APIs experience transient network timeouts, rate limits (HTTP 429),
and service outages. Resilient architectures implement:

* **Exponential Backoff with Jitter:** Avoid thundering herds by spacing retries with randomized delays.
* **Circuit Breakers:** Temporarily redirect traffic to fallback model tiers when error rates exceed thresholds.
* **Model Routing:** Route simple queries to fast, inexpensive models while reserving complex multi-step reasoning for larger foundation models.

Related Topics
--------------

* :doc:`production_rag/index` — Build production retrieval pipelines with citation grounding.
* :doc:`production_rag/llm_gateway` — Centralized LLM gateway telemetry, exact and semantic caching, and token economics.
* :doc:`ai_engineering_concepts/output_reliability` — Prompt injection security and structured output validation.
* :doc:`agents` — Autonomous agent architectures, tool loops, and human-in-the-loop safety.
* :doc:`../data_analytics/model_evaluation` — Traditional machine learning evaluation metrics and confusion matrices.
