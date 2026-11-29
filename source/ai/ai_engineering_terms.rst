.. _ai-engineering-terms:

AI Engineering Terms and Core Vocabulary
========================================

Overview
--------

Production AI engineering spans model internals, retrieval pipelines, autonomous
agent runtimes, communication protocols, evaluation benchmarks, and gateway
operations. This reference brings together core AI engineering terminology in one
place, providing concise architectural definitions and direct links to the
canonical deep-dive guides across the AI curriculum.

The vocabulary is organized across five complementary engineering layers:

1. **Model Architecture and Inference**: How models tokenize text, represent
   meaning, allocate compute, compress weights, and generate outputs.
2. **Retrieval and Knowledge Grounding**: How external documents are chunked,
   embedded, indexed, fused, and reranked for factual grounding.
3. **Agents, Context, and Protocols**: How models plan, manage memory and context
   budgets, invoke tools safely in sandboxes, and collaborate across systems.
4. **Reliability, Evaluation, and Safety**: How teams constrain outputs, detect
   hallucinations, block prompt injections, score quality, and trace live runs.
5. **Gateway Optimization and Routing**: How production proxies cache repeated
   work and route requests across model tiers for speed and unit economics.

Quick-Reference Glossary
------------------------

.. list-table:: Core AI Engineering Terminology
   :header-rows: 1
   :widths: 20 22 38 20
   :class: wrapped-table

   * - Term
     - Engineering Layer
     - Concise Definition
     - Canonical Guide
   * - **A2A** (*Agent2Agent*)
     - Agents & Protocols
     - Open protocol enabling independent agents to discover capabilities, delegate tasks, and exchange results across services.
     - :ref:`ai-protocol-agent2agent`
   * - **AEO** (*Answer Engine Optimization*)
     - AI Search Visibility
     - Working term for improving whether content can support a direct answer in search and assistant experiences.
     - :ref:`ai-search-visibility`
   * - **Agent**
     - Agents & Protocols
     - Application combining a model, instructions, memory, and tools in a bounded loop to pursue a goal.
     - :ref:`ai-agents`
   * - **Agent Harness**
     - Agents & Protocols
     - Outer runtime code wrapping a model—managing context, tools, memory, stopping rules, and permissions.
     - :ref:`concept-agent-harness`
   * - **Agent Orchestration**
     - Agents & Protocols
     - Coordination layer managing execution order, context scoping, failure recovery, guardrails, and human gates across multiple agents.
     - :ref:`ai-agent-orchestration`
   * - **Agent Skills**
     - Agents & Protocols
     - Packaged task instructions, examples, and scripts that an agent loads on demand for repeatable workflows.
     - :ref:`ai-reusable-skills`
   * - **Agentic Coding**
     - Agents & Protocols
     - Coding agent workflow that inspects repositories, edits files, runs tests or linters, and iterates on failures.
     - :ref:`ai-agentic-coding`
   * - **CAG** (*Cache-Augmented Generation*)
     - Retrieval & Grounding
     - Preloading a bounded, static knowledge corpus into a precomputed KV cache to answer queries with zero runtime retrieval.
     - :ref:`ai-cag`
   * - **Chunking**
     - Retrieval & Grounding
     - Splitting source documents into bounded segments before embedding and indexing for retrieval.
     - :ref:`rag-chunking-strategies`
   * - **Compaction**
     - Agents & Protocols
     - Summarizing completed turns and verbose tool outputs mid-run so long agent sessions fit within context limits.
     - :ref:`ai-context-compaction`
   * - **Computer Use**
     - Agents & Protocols
     - Agent capability for operating graphical applications via screenshots or accessibility trees plus mouse and keyboard actions.
     - :ref:`ai-computer-use`
   * - **Context Engineering**
     - Agents & Protocols
     - Selecting, structuring, and pruning instructions, history, retrieved evidence, and tool outputs for each model call.
     - :ref:`ai-context-engineering`
   * - **Context Window**
     - Model & Inference
     - Maximum combined input and output tokens a model can attend to in a single request.
     - :ref:`ai-context-window`
   * - **Distillation**
     - Model & Inference
     - Training a smaller student model to replicate the outputs, logits, or reasoning traces of a larger teacher model.
     - :ref:`ai-model-distillation`
   * - **Embedding**
     - Model & Inference
     - Dense vector of numbers capturing semantic meaning so related concepts sit close together in vector space.
     - :ref:`ai-embedding`
   * - **Evals**
     - Reliability & Safety
     - Automated test suites and benchmarks that score AI system accuracy, groundedness, formatting, and safety.
     - :ref:`ai-evaluation-and-observability`
   * - **Fine-tuning**
     - Model & Inference
     - Updating model weights on curated domain examples to adapt behavior, style, or specialized task accuracy.
     - :ref:`ai-fine-tuning-prompt-engineering`
   * - **GEO** (*Generative Engine Optimization*)
     - AI Search Visibility
     - Working term for improving how generative systems discover and represent source content; selection is platform-dependent.
     - :ref:`ai-search-visibility`
   * - **Guardrails**
     - Reliability & Safety
     - Input and output validation checks that block unsafe prompts, redact PII, enforce schemas, and halt risky actions.
     - :ref:`llm-foundations-13-questions`
   * - **Hallucination**
     - Reliability & Safety
     - Fluent, confident model output containing fabricated or unsupported claims not grounded in evidence.
     - :ref:`ai-hallucinations`
   * - **Human-in-the-Loop**
     - Agents & Protocols
     - Interrupt checkpoint pausing an agent workflow so a person can review, edit, or approve high-impact actions.
     - :ref:`ai-human-in-the-loop`
   * - **Hybrid Search**
     - Retrieval & Grounding
     - Combining sparse lexical search (such as BM25) with dense vector search via rank fusion for higher recall.
     - :ref:`rag-online-retrieval`
   * - **Inference**
     - Model & Inference
     - Executing a trained model on new inputs (prefill and decode) to generate predictions without updating weights.
     - :ref:`ai-inference-and-speculative-decoding`
   * - **KV Cache**
     - Model & Inference
     - Stored Key and Value attention tensors in GPU memory that avoid recomputing prior tokens during generation.
     - :ref:`concept-kv-cache`
   * - **LLM-as-a-Judge**
     - Reliability & Safety
     - Using an evaluator language model with explicit rubrics to grade another system's outputs at scale.
     - :ref:`genai-pillar-evals`
   * - **Loop Engineering**
     - Agents & Protocols
     - Practical term for designing feedback, retries, state updates, budgets, and stopping rules around repeated agent actions.
     - :ref:`ai-agent-loop-engineering`
   * - **LoRA** (*Low-Rank Adaptation*)
     - Model & Inference
     - Parameter-efficient fine-tuning that freezes base weights and trains small low-rank adapter matrices.
     - :ref:`concept-lora`
   * - **MCP** (*Model Context Protocol*)
     - Agents & Protocols
     - Open JSON-RPC standard connecting AI applications to external tools, resources, and prompt templates.
     - :ref:`ai-protocol-mcp`
   * - **Memory**
     - Agents & Protocols
     - State persisted across agent steps or sessions (working scratchpad, semantic facts, episodic summaries, procedures).
     - :ref:`ai-agent-memory`
   * - **Model Router**
     - Gateway & Routing
     - Gateway component directing each request to the optimal model or provider based on complexity, cost, and health.
     - :ref:`LLM Gateway <llm-gateway>`
   * - **MoE** (*Mixture of Experts*)
     - Model & Inference
     - Sparse architecture where a gating router activates only a subset of specialized expert subnetworks per token.
     - :ref:`concept-mixture-of-experts`
   * - **Multi-Agent System**
     - Agents & Protocols
     - Coordinating multiple specialized agents—via orchestrators, handoffs, or parallel fan-out—to divide complex work.
     - :ref:`ai-agent-orchestration`
   * - **Observability**
     - Reliability & Safety
     - Distributed tracing and telemetry capturing every model call, tool invocation, token count, cost, and latency span.
     - :ref:`ai-evaluation-and-observability`
   * - **Prompt Caching**
     - Gateway & Routing
     - Reusing precomputed KV-cache states for repeated prompt prefixes to lower prefill latency and input token cost.
     - :ref:`Prompt Caching <ai-prompt-caching>`
   * - **Prompt Injection**
     - Reliability & Safety
     - Adversarial instructions hidden in user input or retrieved data that attempt to hijack model behavior or tool calls.
     - :ref:`ai-prompt-injection`
   * - **Quantization**
     - Model & Inference
     - Storing model weights in lower-precision formats (such as INT8 or INT4) to shrink memory usage and speed up inference.
     - :ref:`ai-quantization`
   * - **RAG** (*Retrieval-Augmented Generation*)
     - Retrieval & Grounding
     - Retrieving relevant external documents at query time and grounding the model's response in those passages.
     - :ref:`production-rag`
   * - **Reasoning Model**
     - Model & Inference
     - Model trained to spend test-time compute generating intermediate reasoning steps before producing a final answer.
     - :ref:`ai-reasoning-models`
   * - **Reranker**
     - Retrieval & Grounding
     - Second-stage model (typically a cross-encoder) that scores query-document pairs jointly to reorder search results.
     - :ref:`rag-online-retrieval`
   * - **Sandbox**
     - Agents & Protocols
     - Isolated execution environment (container, microVM, or Wasm isolate) where agents safely run untrusted code or commands.
     - :ref:`ai-agent-sandboxing`
   * - **Semantic Cache**
     - Gateway & Routing
     - Vector-backed cache returning stored completions when a new query is semantically equivalent to a prior request.
     - :ref:`LLM Gateway <llm-gateway>`
   * - **SLM** (*Small Language Model*)
     - Model & Inference
     - Compact model (typically 1B–10B parameters) cheap and fast enough for local, edge, or specialized high-volume serving.
     - :ref:`ai-small-language-models`
   * - **Speculative Decoding**
     - Model & Inference
     - Lossless acceleration technique where a small draft model proposes candidate tokens verified in parallel by a large model.
     - :ref:`ai-inference-and-speculative-decoding`
   * - **Structured Outputs**
     - Reliability & Safety
     - Constraining model generation to conform strictly to a typed schema such as JSON Schema.
     - :ref:`ai-structured-outputs`
   * - **Tokens**
     - Model & Inference
     - Subword text units that language models tokenize, process, generate, and bill against.
     - :ref:`ai-tokens`
   * - **Tool Calling**
     - Agents & Protocols
     - Mechanism where a model emits a structured function invocation request for the host application to validate and execute.
     - :ref:`ai-tool-calling`
   * - **TTFT** (*Time to First Token*)
     - Model & Inference
     - Elapsed time from submitting a request until the first generated token streams back—the primary perceived latency metric.
     - :ref:`genai-pillar-production`
   * - **Vector Database**
     - Retrieval & Grounding
     - Specialized storage and ANN indexing engine built for fast similarity search over high-dimensional embeddings.
     - :ref:`ai-vector-database`

Architectural Layer Map
-----------------------

Use the groupings below to jump directly from a concept area to its full
architectural guide.

Model Architecture and Inference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Representation & Compute:** :ref:`Tokens <ai-tokens>`,
  :ref:`Embedding <ai-embedding>`, :ref:`Context Window <ai-context-window>`,
  :ref:`KV Cache <concept-kv-cache>`, and :ref:`MoE <concept-mixture-of-experts>`.
* **Model Families & Specialization:** :ref:`SLM <ai-small-language-models>`,
  :ref:`Reasoning Model <ai-reasoning-models>`,
  :ref:`Fine-tuning <ai-fine-tuning-prompt-engineering>`,
  :ref:`LoRA <concept-lora>`, and :ref:`Distillation <ai-model-distillation>`.
* **Serving Optimization:** :ref:`Inference & Speculative Decoding <ai-inference-and-speculative-decoding>`,
  :ref:`Quantization <ai-quantization>`, and :ref:`TTFT <genai-pillar-production>`.

Retrieval and Knowledge Grounding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Ingestion & Storage:** :ref:`Chunking <rag-chunking-strategies>` and
  :ref:`Vector Database <ai-vector-database>`.
* **Search & Synthesis:** :ref:`RAG <production-rag>`,
  :ref:`CAG <ai-cag>`, and
  :ref:`Hybrid Search & Reranker <rag-online-retrieval>`.

Agents, Context, and Protocols
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Core Runtime:** :ref:`Agent <ai-agents>`,
  :ref:`Agent Harness <concept-agent-harness>`,
  :ref:`Agent Orchestration <ai-agent-orchestration>`,
  :ref:`Agent Skills <ai-reusable-skills>`,
  :ref:`Memory <ai-agent-memory>`, and
  :ref:`Multi-Agent System <ai-multi-agent-systems>`.
* **Context & Execution:** :ref:`Context Engineering <ai-context-engineering>`,
  :ref:`Compaction <ai-context-compaction>`,
  :ref:`Agentic Coding <ai-agentic-coding>`,
  :ref:`Loop Engineering <ai-agent-loop-engineering>`,
  :ref:`Computer Use <ai-computer-use>`,
  :ref:`Sandbox <ai-agent-sandboxing>`, and
  :ref:`Human-in-the-Loop <ai-human-in-the-loop>`.
* **Connectivity Standards:** :ref:`Tool Calling <ai-tool-calling>`,
  :ref:`MCP <ai-protocol-mcp>`, and :ref:`A2A <ai-protocol-agent2agent>`.

Reliability, Evaluation, and Gateway Operations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Quality & Safety:** :ref:`Hallucination <ai-hallucinations>`,
  :ref:`Structured Outputs <ai-structured-outputs>`,
  :ref:`Evals & Observability <ai-evaluation-and-observability>`,
  :ref:`LLM-as-a-Judge <genai-pillar-evals>`,
  :ref:`Prompt Injection <ai-prompt-injection>`, and
  :ref:`Guardrails <llm-foundations-13-questions>`.
* **Gateway Efficiency:** :ref:`Model Router & Semantic Cache <llm-gateway>` and
  :ref:`Prompt Caching <ai-prompt-caching>`.

.. _ai-retrieval-and-model-formulas:

Nine formulas for search and language models
--------------------------------------------

A document assistant can rank passages using vector or keyword search, then
give selected passages to a language model. The quantities below answer
different questions along that path.

Vector search
~~~~~~~~~~~~~

* **Dot product.** :math:`a \cdot b = \sum_i a_i b_i` adds the products of
  corresponding coordinates. A larger norm can increase a dot product even
  when the direction is unchanged.
* **L2 norm.** :math:`\lVert a\rVert_2 = \sqrt{\sum_i a_i^2}` is a vector's
  length. Dividing by that length gives a unit vector when the norm is nonzero.
* **Cosine similarity.** :math:`(a\cdot b) / (\lVert a\rVert_2 \lVert b\rVert_2)`
  compares direction for two nonzero vectors.
* **Euclidean distance.** :math:`d(a,b) = \sqrt{\sum_i (a_i-b_i)^2}` measures
  straight-line distance. Smaller values mean closer vectors. For unit
  vectors, squared distance equals twice one minus cosine similarity, so both
  metrics give equivalent rankings.
* **Top-k retrieval.** :math:`\operatorname{TopK}_{d \in D} s(q,d)` selects
  the :math:`k` candidates with the highest similarity scores for query
  :math:`q`. For distance, select the smallest values instead. Apply access
  filters before passing retrieved passages into the model context.

For :math:`a=(3,4)` and :math:`b=(4,3)`, both norms are 5, the dot product is
24, cosine similarity is 0.96, and distance is :math:`\sqrt{2}`. To see which
metrics fit an embedding model, see :doc:`vector_database/similarity_search`.

Keyword search
~~~~~~~~~~~~~~

**BM25** scores a document :math:`d` against the terms :math:`t` in a query
:math:`q`. A common form is:

.. math::

   \operatorname{BM25}(q,d) =
   \sum_{t\in q} \operatorname{IDF}(t)
   \frac{f(t,d)(k_1+1)}
        {f(t,d)+k_1(1-b+b\,|d|/\overline L)}

Here :math:`f(t,d)` is term frequency, :math:`|d|` is document length, and
:math:`\overline L` is average length. IDF gives rarer terms more weight,
:math:`k_1` controls how quickly repeated occurrences lose impact, and
:math:`b` controls length normalization. Search engines may use equivalent
ranking forms or vary boosts and IDF details. Use lexical retrieval for
identifiers and named terms, and see :doc:`production_rag/retrieval_and_generation`
for combining lexical and vector rankings.

Model computations and measurement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Softmax.** :math:`p_i = \exp(z_i)/\sum_j\exp(z_j)` maps logits to positive
  weights that sum to one. Subtract the largest logit before exponentiating
  for numerical stability. Softmax weights over retrieved scores have no
  inherent guarantee of calibrated relevance.
* **Scaled dot-product attention.** :math:`\operatorname{softmax}(QK^\top/\sqrt{d_k})V`
  compares queries :math:`Q` with keys :math:`K`, normalizes scores across key
  positions for each query, and uses the result to weight values :math:`V`.
  The key width is :math:`d_k`. A causal model masks future positions before
  normalization. See :doc:`llm_foundations` for the model architecture.
* **Perplexity.** :math:`\exp(-\frac{1}{N}\sum_i \log p_\theta(x_i\mid x_{<i}))`
  is the exponential of a causal model's mean negative log probability on
  :math:`N` scored tokens. Lower means the model assigned more probability to
  the supplied text. Compare runs on equivalent evaluation text, tokenization,
  and context settings. Use separate checks for retrieval and answer quality.

For implementation details, see the
`Elasticsearch BM25 reference <https://www.elastic.co/docs/reference/elasticsearch/index-settings/similarity>`__
and the `Transformers perplexity guide <https://huggingface.co/docs/transformers/perplexity>`__.

Related Guides
--------------

* :doc:`core_ai_concepts` — Deep architectural walkthrough of the 8 core model and runtime mechanisms.
* :doc:`llm_foundations` — End-to-end foundations, mathematical formulations, and production triage matrix.
* :doc:`agents` — Agent architectures, loops, memory, skills, coding, computer use, sandboxes, and HITL.
* :doc:`agent_orchestration` — Multi-agent coordination topologies, failure cascades, reliability controls, and frameworks.
* :doc:`production_rag/index` — Production retrieval, chunking, hybrid search, reranking, and LLM gateways.
* :doc:`cache_augmented_generation` — Precomputed KV-cache grounding (CAG) and RAG vs. CAG trade-offs.
* :doc:`evaluation_and_observability` — Automated evals, LLM-as-a-judge, guardrails, and OpenTelemetry tracing.
