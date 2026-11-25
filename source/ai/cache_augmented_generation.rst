.. _ai-cache-augmented-generation:

.. _ai-cag:

.. _rag-vs-cag:

Cache-Augmented Generation (CAG) and RAG Comparison
===================================================

**Cache-Augmented Generation (CAG)** grounds a language model by preloading a
curated, bounded knowledge base directly into the model's context window and
precomputing its **Key-Value (KV) attention cache** before user queries arrive.
Instead of searching a vector database on every request, CAG reuses the saved
KV state so the model only processes the incoming query tokens and generates an
answer with zero retrieval latency.

.. figure:: assets/rag-vs-cag-architecture.svg
   :alt: Architectural comparison contrasting RAG, which embeds queries and retrieves top-K chunks per request, against CAG, which precomputes a KV cache from static knowledge offline and answers live queries with zero retrieval.
   :align: center
   :width: 100%
   :class: topic-infographic

   RAG retrieves relevant passages dynamically at query time, whereas CAG preloads curated knowledge into a reusable KV cache to eliminate runtime search.

Overview: Two Grounding Paradigms
---------------------------------

Both :doc:`Retrieval-Augmented Generation (RAG) <production_rag/index>` and
Cache-Augmented Generation (CAG) solve the same core limitation: pretrained
language models have static weights and cannot reliably recall private,
specialized, or recently changed facts from pretraining memory alone.

* **RAG (Dynamic Query-Time Grounding):** Stores external knowledge in vector
  and lexical indexes. For each user prompt, the application retrieves the
  top-:math:`k` relevant chunks, optionally reranks and filters them, and
  assembles a bounded prompt for generation. See :doc:`production_rag/index`
  for the complete ingestion, chunking, retrieval, and evaluation architecture.
* **CAG (Precomputed Context Grounding):** Eliminates the runtime retrieval
  stage altogether when the entire relevant knowledge base fits comfortably
  inside the model's context window and remains relatively stable. The corpus is
  pre-encoded once into KV-cache tensors, and every subsequent query executes
  against that precomputed internal state.

How Cache-Augmented Generation Works
------------------------------------

A CAG workflow splits computation into a one-time offline precomputation phase
and a streamlined online inference phase, building directly on autoregressive
:ref:`KV cache state reuse <concept-kv-cache>`.

Phase 1: Offline Corpus Curation and KV Cache Precomputation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Curate and Normalize Knowledge:**
   Assemble the complete target corpus (such as product documentation, API
   reference specifications, policy handbooks, or a bounded codebase summary) and
   verify that its total token count fits well within the model's effective
   context window, leaving sufficient headroom for user queries, conversation
   turns, and generated output tokens.
2. **Construct a Deterministic Prefix:**
   Format system instructions and the curated knowledge into an immutable prompt
   prefix. Do not place per-request variables (such as timestamps, session IDs,
   or user names) ahead of or inside the corpus block—any token change invalidates
   subsequent KV states across attention layers.
3. **Precompute and Store the KV Cache:**
   Run a single **prefill** forward pass over the formatted prefix. The model
   computes and stores the Key (:math:`K`) and Value (:math:`V`) tensors for
   every transformer layer and attention head. Depending on the serving stack,
   this state is either:

   * **Explicitly serialized or pinned in memory** (common in local or
     self-hosted serving with PyTorch/Transformers ``DynamicCache``, vLLM
     Automatic Prefix Caching, or SGLang RadixAttention) so the exact tensor
     state can be reloaded or kept resident in GPU VRAM or host RAM.
   * **Retained via provider prompt prefix caching** (see
     :ref:`prompt caching <ai-prompt-caching>`), where inference APIs cache KV states for
     matching long prompt prefixes across requests within a provider-managed
     time-to-live (TTL) window.

Phase 2: Live Zero-Retrieval Query Execution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Receive the User Query:**
   Take the incoming question without invoking an embedding model, vector
   database, or reranker.
2. **Load or Attach the Cached KV State:**
   Restore the precomputed KV cache for the corpus prefix into active GPU
   memory (or hit the warm prefix slot in the inference engine).
3. **Prefill Query Only and Decode:**
   Because the corpus tokens are already represented in the KV cache, the model
   runs prefill **only over the short query suffix** and immediately begins
   autoregressive token decoding. Cross-document relationships across the
   preloaded corpus are evaluated directly by full self-attention without
   chunk-boundary fragmentation.

Operational Constraints: Memory, Context Limits, and Cache Refresh
------------------------------------------------------------------

Eliminating retrieval shifts operational bottlenecks from search accuracy and
index latency to GPU memory capacity, context attention quality, and cache
lifecycle management.

* **VRAM and Memory Footprint:**
  As detailed in :ref:`concept-kv-cache`, KV cache size grows linearly with the
  number of preloaded tokens :math:`N_{\text{seq}}`, model depth
  :math:`n_{\text{layers}}`, KV head count, and precision. Keeping a 100k-token
  corpus warm in VRAM competes directly with batch concurrency and active user
  sessions; engines mitigate this using Grouped-Query Attention (GQA), KV
  quantization (FP8/INT8), or host-RAM / NVMe KV offloading.
* **Context Window Ceiling and Attention Dilution:**
  CAG cannot scale to corpora larger than the model's context window (commonly
  128k to 1M tokens). Even within technical limits, packing excessive noisy
  material into a static prefix can degrade recall on fine details ("lost in the
  middle"; see :doc:`production_rag/retrieval_and_generation`). Curate tightly
  rather than dumping raw unedited archives.
* **Cache Invalidation and Refresh:**
  Whenever a source document changes, the KV cache must be rebuilt from the
  first modified token onward. Version cache artifacts using a cryptographic
  fingerprint (such as ``SHA-256`` of model ID, tokenizer version, system rules,
  and corpus text) and swap warmed KV snapshots atomically during updates.
* **Access Control Boundaries:**
  If different tenants or user roles have different document permissions, a
  single global KV cache cannot isolate restricted records. Per-role KV caches
  multiply memory requirements, making :doc:`RAG with RBAC pre-filtering
  <production_rag/retrieval_and_generation>` preferable for granular permissions.

RAG vs. CAG: Architectural Comparison
-------------------------------------

The table below compares query-time retrieval (RAG) and cache-augmented
generation (CAG) across architecture, latency, data freshness, and resource
trade-offs.

.. list-table:: Architectural Comparison: RAG vs. CAG
   :header-rows: 1
   :widths: 20 40 40

   * - Dimension
     - Retrieval-Augmented Generation (RAG)
     - Cache-Augmented Generation (CAG)
   * - **Knowledge Loading**
     - On demand; retrieves top-:math:`k` relevant chunks at query time.
     - Preloaded; encodes the full curated corpus into a prompt prefix once.
   * - **Retrieval Pipeline**
     - Required per query (embedding, vector/BM25 search, optional reranking).
     - Eliminated at runtime (zero search or reranking hops).
   * - **KV Cache Role**
     - Optional serving optimization (e.g., caching static system instructions).
     - Core mechanism; precomputed :math:`K, V` tensors hold the corpus state.
   * - **Corpus Scale**
     - Unbounded; scales from thousands to billions of documents.
     - Bounded by the model's context window and available KV memory.
   * - **Knowledge Updates**
     - Incremental; upsert or delete individual document chunks in the index.
     - Coarse-grained; requires recomputing the KV cache on corpus changes.
   * - **Latency & Consistency**
     - Higher and more variable due to search, network hops, and dynamic top-:math:`k` sets.
     - Lower, predictable TTFT and consistent grounding across repeated runs.
   * - **Failure Modes**
     - Missed retrieval recall, chunk-boundary splits, or noisy top-:math:`k` distractors.
     - Stale cache state, context overflow, VRAM exhaustion, or mid-context drift.
   * - **Access Control (RBAC)**
     - Enforces per-user or per-tenant filtering prior to prompt assembly.
     - Best suited to shared knowledge bases without per-user ACL variance.
   * - **Ideal Use Case**
     - Large, fast-changing, multi-tenant enterprise repositories.
     - Smaller, relatively static reference sets prioritizing speed and holistic synthesis.

Choosing Between RAG, CAG, and Hybrid Architectures
---------------------------------------------------

Use the following engineering criteria when selecting a grounding strategy,
building on the trade-offs in :doc:`production_rag/advanced_retrieval`:

1. **Choose CAG when:**

   * The authoritative corpus is **bounded and relatively static** (for example,
     a 30k–80k token API manual, compliance standard, onboarding handbook, or
     fixed FAQ set).
   * Queries require **global or cross-section reasoning** across the entire
     artifact where chunking might sever references.
   * Low, predictable Time-to-First-Token (TTFT) and eliminating vector
     database infrastructure justify the memory footprint of the cached prefix.

2. **Choose RAG when:**

   * The knowledge base **exceeds safe context limits** or grows continuously
     (tickets, logs, wikis, multi-gigabyte PDFs).
   * Facts update frequently and answers must reflect **fresh edits within
     seconds or minutes** without rebuilding large prefix caches.
   * Strict **per-user authorization (RBAC)**, source-level citations, or
     cost control via minimal prompt tokens (see :doc:`production_rag/llm_gateway`)
     are primary requirements.

3. **Combine Both in a Hybrid CAG + RAG Pattern:**

   * **CAG Layer (Warm Shared Prefix):** Preload stable domain rules, schema
     definitions, canonical glossaries, and core reference manuals in the
     cached prefix so every request pays near-zero prefill cost for baseline
     domain knowledge.
   * **RAG Layer (Dynamic Suffix):** Retrieve volatile operational records,
     recent incidents, or user-specific documents at query time and append them
     after the cached prefix immediately before the user's question.

Implementation Pattern: Explicit KV Cache Reuse
-----------------------------------------------

In self-hosted inference workflows, CAG precomputes the corpus KV tensors once
and clones or restores that prefix cache for each incoming query so the corpus
is never re-tokenized or re-prefilled.

.. code-block:: python

   import copy
   import torch
   from transformers import AutoModelForCausalLM, AutoTokenizer, DynamicCache

   MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"  # Example local instruction model
   tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
   model = AutoModelForCausalLM.from_pretrained(
       MODEL_ID,
       torch_dtype=torch.bfloat16,
       device_map="auto",
   )

   def build_corpus_kv_cache(corpus_text: str) -> tuple[DynamicCache, int]:
       """Phase 1 (Offline): Prefill immutable corpus prefix once and store KV state."""
       prefix_prompt = (
           "<|system|>\n"
           "Answer strictly using the reference documentation below.\n"
           f"<knowledge>\n{corpus_text}\n</knowledge>\n"
       )
       inputs = tokenizer(prefix_prompt, return_tensors="pt").to(model.device)
       kv_cache = DynamicCache()

       with torch.no_grad():
           outputs = model(
               **inputs,
               past_key_values=kv_cache,
               use_cache=True,
           )
       return outputs.past_key_values, inputs["input_ids"].shape[1]

   def answer_with_cag(
       query: str,
       base_kv_cache: DynamicCache,
       prefix_len: int,
       max_new_tokens: int = 256,
   ) -> str:
       """Phase 2 (Online): Reuse precomputed KV state without re-encoding corpus."""
       # Clone or slice prefix cache so per-query decoded tokens do not mutate the shared cache
       request_cache = copy.deepcopy(base_kv_cache)
       query_prompt = f"<|user|>\n{query}\n<|assistant|>\n"
       query_inputs = tokenizer(
           query_prompt,
           return_tensors="pt",
           add_special_tokens=False,
       ).to(model.device)

       total_len = prefix_len + query_inputs["input_ids"].shape[1]
       attention_mask = torch.ones((1, total_len), device=model.device, dtype=torch.long)

       with torch.no_grad():
           output_ids = model.generate(
               input_ids=query_inputs["input_ids"],
               attention_mask=attention_mask,
               past_key_values=request_cache,
               max_new_tokens=max_new_tokens,
               do_sample=False,
           )

       # Slice off query tokens to return only newly generated answer tokens
       generated = output_ids[0, query_inputs["input_ids"].shape[1]:]
       return tokenizer.decode(generated, skip_special_tokens=True)

.. note::

   In production multi-user servers (such as **vLLM** with Automatic Prefix
   Caching or **SGLang** RadixAttention), paged KV blocks are shared
   automatically across concurrent requests via copy-on-write prefix trees,
   eliminating the need to deep-copy tensors manually per request.

Verification and Common Pitfalls
--------------------------------

Before deploying CAG in production, verify behavior under realistic traffic:

1. **Measure Cache Hit Rate and TTFT:**
   Confirm via inference telemetry that live queries hit the precomputed KV
   prefix rather than triggering full corpus prefill on every call.
2. **Audit Prefix Determinism:**
   Ensure no dynamic metadata (request timestamps, trace IDs, user greetings)
   appears before the cached knowledge block; a single changed prefix token
   forces full recomputation.
3. **Validate Answer Groundedness Under Full Context:**
   Run the same golden evaluation set against both RAG and CAG (see
   :doc:`production_rag/operations` and :doc:`evaluation_and_observability`).
   Verify that large static prefixes do not cause attention drift on buried
   clauses compared to focused top-:math:`k` retrieval.
4. **Automate Stale-Cache Eviction:**
   Tie corpus CI/CD or document publishing pipelines to cache invalidation so
   superseded policies cannot remain pinned in serving memory.

Related Topics
--------------

* :doc:`production_rag/index` covers end-to-end RAG ingestion, retrieval, and synthesis.
* :doc:`production_rag/advanced_retrieval` compares targeted RAG against long-context prompting and covers query transformations and GraphRAG.
* :doc:`agentic_rag` covers adaptive routing, Corrective RAG (CRAG), and Self-RAG loops.
* :ref:`concept-kv-cache` explains Key-Value cache mechanics, VRAM sizing formulas, GQA, and PagedAttention.
* :ref:`Prompt caching <ai-prompt-caching>` and :doc:`production_rag/llm_gateway` cover provider prefix caching, semantic caching, and token unit economics.
