Production LLM Gateway: Telemetry, Caching, and Token Economics
================================================================

.. _llm-gateway:

.. _production-llm-gateway:

In production, client applications—such as customer support chatbots, internal
developer copilots, and scheduled batch jobs—must never communicate directly with
external foundation model endpoints. Invoking upstream APIs (OpenAI, Anthropic,
Google Gemini, or self-hosted Ollama) directly leads to unmonitored financial
spikes, duplicate queries, rate-limit outages, and lack of auditability.

An **LLM Gateway** functions as an intelligent proxy and governance layer between
client applications and downstream model providers. It enforces unit economics,
serves cached responses, directs prompts to cost-effective models, and powers
diagnostic explainability.

.. figure:: assets/llm-gateway-architecture-and-token-optimization.svg
   :alt: Architectural diagram of a production LLM Gateway illustrating client applications, the gateway orchestration layer with its four operational pillars (count, cache, route, explain), multi-provider backends, and token economics.
   :align: center
   :width: 100%
   :class: topic-infographic

   A production LLM Gateway intercepts and manages all model interactions across four operational pillars: Count, Cache, Route, and Explain.

The Four Operational Pillars
----------------------------

A resilient LLM gateway architecture is built upon four core responsibilities:

1. COUNT: Telemetry, Token Accounting, and Attribution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every incoming request must be tracked and attributed before and after model
execution:

* **Token Accounting:** Records prompt tokens, completion tokens, and cached
  tokens per request using provider response headers and Byte-Pair Encoding
  (BPE) tokenizers (such as ``tiktoken``).
* **Cost Attribution:** Enforces per-team, per-project, and per-environment
  (development, staging, production) financial tagging. Each API key or service
  token maps to a specific budget center.
* **Latency & SLA Telemetry:** Measures end-to-end latency, provider time-to-first-token
  (TTFT), downstream network transit time, and tail latencies (:math:`p_{50}`,
  :math:`p_{95}`, :math:`p_{99}`).
* **Distributed Tracing:** Emits OpenTelemetry spans capturing request headers,
  prompt signatures, caller identity, model identifiers, and error codes.

2. CACHE: Exact Match and Semantic Caching
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Up to 30% to 45% of production LLM queries in enterprise settings are identical
or semantically equivalent repeat questions. The gateway implements a two-tier
caching strategy:

* **Tier 1: Exact Hash Caching (SHA-256):**
  A deterministic cryptographic hash computed across the normalized system
  instructions, prompt text, model identifier, and sampling parameters:

  .. math::

     \text{Key} = \text{SHA256}(\text{Prompt} \parallel \text{Model} \parallel \text{Temperature})

  A Redis lookup returns the cached response in sub-millisecond time with zero
  model token expenditure.
* **Tier 2: Semantic Vector Caching:**
  For reworded or paraphrased questions (e.g., *"How do I reset my password?"* vs.
  *"Where can I change my login password?"*), the gateway vectorizes the input
  prompt and evaluates cosine similarity against a vector store of previously
  answered prompts (such as Redis with RediSearch, Qdrant, or pgvector).
  If cosine similarity exceeds a strict threshold (typically :math:`\ge 0.95`), the
  gateway serves the cached response without invoking downstream model APIs.

3. ROUTE: Dynamic Model Tiering and Resilient Fallback
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Not every prompt requires an expensive frontier reasoning model:

* **Intelligent Model Tiering:** The gateway inspects input complexity, prompt
  length, and user tier. Simple tasks (text classification, summarization, entity
  extraction, and basic FAQ replies) route to lightweight, fast models (e.g.,
  Google Gemini 2.5 Flash, Anthropic Claude 3.5 Haiku, or local Ollama instances).
  Only tasks requiring deep reasoning, multi-step problem solving, or code
  synthesis escalate to frontier models (e.g., GPT-4o, Claude 3.5 Sonnet).
* **Automated Rate-Limit Handling (HTTP 429):** When a provider returns rate-limit
  status codes or hits token-per-minute (TPM) ceilings, the gateway executes
  exponential backoff with jitter and automatically fails over to an alternative
  provider endpoint without throwing errors to the client application.
* **Health Probing & Circuit Breaking:** Actively monitors upstream provider
  error rates. If a provider experiences an outage (HTTP 500/503), the gateway
  opens the circuit and redirects traffic to a backup model family conforming to
  the same normalized API contract.

4. EXPLAIN: RAG-Powered Cost Advisory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The gateway embeds or coordinates with an automated **RAG Cost Advisor**. By
correlating its own relational operational logs (token consumption, latency,
and error frequency) with ingested vendor rate cards and contract terms, the
gateway can answer diagnostic questions directly:

* *"Where did our AI spend go this week?"*
* *"Why did team 'search-platform' experience a 60% increase in token expenditure?"*
* *"Which model tier accounted for the highest completion token overhead?"*

The advisor executes the 8-hop multi-source lifecycle detailed in
:ref:`rag-multi-source-request-lifecycle`, returning grounded answers with
auditable citations.

Token Economics: Targeted RAG vs. Full-Document Stuffing
--------------------------------------------------------

A critical operational rationale for RAG is prompt token conservation.
Language models accept context windows ranging from 8,192 to over 1,000,000 tokens.
However, injecting entire organizational documentation manuals into every prompt
is economically catastrophic and operationally inefficient.

Consider an organization maintaining a **200-page operational manual** containing
approximately 80,000 words (~100,000 tokens):

* **Naive Context Stuffing:** Every query sends the entire 100,000-token document
  in the prompt context.
* **Targeted RAG:** The document is split into 300–800 token chunks. The retriever
  extracts only the **top-4 most relevant passages** (~1,500 tokens total) and
  injects them alongside the user query.

Mathematical Savings Formulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The monthly cost savings achieved by RAG over naive context stuffing is:

.. math::

   C_{\text{saved}} = N \times (T_{\text{full}} - T_{\text{RAG}}) \times P_{\text{in}}

Where:

* :math:`N` = Number of monthly client queries.
* :math:`T_{\text{full}}` = Token size of the entire unchunked documentation corpus.
* :math:`T_{\text{RAG}}` = Token size of the top-:math:`k` retrieved passages.
* :math:`P_{\text{in}}` = Price per input token in USD (e.g., \$2.50 per 1,000,000 tokens for GPT-4o).

Worked Numerical Comparison
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Assuming :math:`N = 10,000` queries per month, :math:`T_{\text{full}} = 100,000` tokens,
:math:`T_{\text{RAG}} = 1,500` tokens, and :math:`P_{\text{in}} = \$2.50 / 1,000,000` tokens:

.. list-table:: Monthly Cost Comparison (10,000 Queries)
   :header-rows: 1
   :widths: 25 35 40

   * - Approach
     - Prompt Tokens per Query
     - Monthly Input Token Cost
   * - **Naive Document Stuffing**
     - 100,000 tokens
     - :math:`10,000 \times 100,000 \times \frac{\$2.50}{10^6} = \mathbf{\$2,500.00}`
   * - **Targeted RAG Retrieval**
     - 1,500 tokens
     - :math:`10,000 \times 1,500 \times \frac{\$2.50}{10^6} = \mathbf{\$37.50}`
   * - **Net Savings**
     - **98,500 tokens saved (98.5%)**
     - **\$2,462.50 / month saved (98.5% reduction)**

Beyond direct financial savings, reducing input tokens from 100,000 to 1,500
decreases prefill latency by seconds and dramatically reduces attention dilution
across the context window.

Python Reference Gateway Implementation
---------------------------------------

Below is a production-ready asynchronous LLM Gateway router built with FastAPI,
Pydantic, and an in-memory SHA-256 exact match cache with dynamic model tiering:

.. code-block:: python

   import hashlib
   import json
   import time
   from typing import Dict, List, Optional
   from fastapi import FastAPI, HTTPException, Request
   from pydantic import BaseModel, Field

   app = FastAPI(title="TokenOptimise LLM Gateway", version="2.0.0")

   # In-memory mock cache and telemetry log
   CACHE_STORE: Dict[str, str] = {}
   TELEMETRY_LOGS: List[Dict] = []

   # Rate card configuration ($ per 1M tokens)
   RATE_CARD = {
       "gemini-2.5-flash": {"prompt": 0.15, "completion": 0.60},
       "gpt-4o": {"prompt": 2.50, "completion": 10.00},
       "claude-3-5-sonnet": {"prompt": 3.00, "completion": 15.00},
   }

   class GatewayRequest(BaseModel):
       team_id: str = Field(..., description="Cost center identifier")
       prompt: str = Field(..., description="User query or task prompt")
       complexity: str = Field(default="auto", description="simple | complex | auto")
       max_tokens: int = Field(default=512, gt=0)

   class GatewayResponse(BaseModel):
       model_used: str
       content: str
       prompt_tokens: int
       completion_tokens: int
       cost_usd: float
       latency_ms: float
       cache_hit: bool

   def compute_exact_cache_key(prompt: str, model: str) -> str:
       """Generate deterministic SHA-256 hash for exact prompt caching."""
       payload = f"{prompt.strip().lower()}:{model}".encode("utf-8")
       return hashlib.sha256(payload).hexdigest()

   def route_model(prompt: str, requested_complexity: str) -> str:
       """Select cost-effective model based on task complexity."""
       if requested_complexity == "complex" or len(prompt) > 2000 or "code" in prompt.lower():
           return "gpt-4o"
       return "gemini-2.5-flash"

   @app.post("/v1/chat/completions", response_model=GatewayResponse)
   async def handle_gateway_chat(req: GatewayRequest):
       start_time = time.perf_counter()

       # 1. ROUTE: Determine appropriate model tier
       selected_model = route_model(req.prompt, req.complexity)

       # 2. CACHE: Check exact match cache
       cache_key = compute_exact_cache_key(req.prompt, selected_model)
       if cache_key in CACHE_STORE:
           elapsed = (time.perf_counter() - start_time) * 1000.0
           return GatewayResponse(
               model_used=selected_model,
               content=CACHE_STORE[cache_key],
               prompt_tokens=0,
               completion_tokens=0,
               cost_usd=0.0,
               latency_ms=round(elapsed, 2),
               cache_hit=True
           )

       # 3. EXECUTE: Simulate downstream model invocation
       # In production, dispatch via httpx.AsyncClient with timeout and retries
       simulated_content = f"Grounded response for: {req.prompt[:30]}..."
       prompt_tokens = len(req.prompt.split()) * 2
       completion_tokens = len(simulated_content.split()) * 2

       # 4. COUNT: Calculate exact unit cost and log telemetry
       rates = RATE_CARD.get(selected_model, {"prompt": 1.0, "completion": 2.0})
       cost_usd = (
           (prompt_tokens / 1_000_000.0) * rates["prompt"] +
           (completion_tokens / 1_000_000.0) * rates["completion"]
       )

       elapsed = (time.perf_counter() - start_time) * 1000.0

       # Store in cache and telemetry ledger
       CACHE_STORE[cache_key] = simulated_content
       TELEMETRY_LOGS.append({
           "team_id": req.team_id,
           "model": selected_model,
           "prompt_tokens": prompt_tokens,
           "completion_tokens": completion_tokens,
           "cost_usd": cost_usd,
           "latency_ms": elapsed
       })

       return GatewayResponse(
           model_used=selected_model,
           content=simulated_content,
           prompt_tokens=prompt_tokens,
           completion_tokens=completion_tokens,
           cost_usd=round(cost_usd, 6),
           latency_ms=round(elapsed, 2),
           cache_hit=False
       )

   @app.get("/v1/telemetry/summary")
   async def get_telemetry_summary():
       """Endpoint consumed by the RAG Cost Advisor."""
       total_spend = sum(log["cost_usd"] for log in TELEMETRY_LOGS)
       total_calls = len(TELEMETRY_LOGS)
       return {
           "total_calls": total_calls,
           "total_spend_usd": round(total_spend, 4),
           "cached_entries": len(CACHE_STORE),
           "recent_logs": TELEMETRY_LOGS[-10:]
       }

Verification and Operational Monitoring
---------------------------------------

Verify gateway behavior using ``curl``:

.. code-block:: bash

   # 1. First execution: Cache miss, routed to Gemini Flash
   curl -X POST http://localhost:8000/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"team_id": "analytics", "prompt": "Summarize quarterly cloud spend"}'

   # 2. Second execution: Cache hit (0ms latency, $0.00 cost)
   curl -X POST http://localhost:8000/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"team_id": "analytics", "prompt": "Summarize quarterly cloud spend"}'

   # 3. Inspect aggregated telemetry for RAG Cost Advisor
   curl http://localhost:8000/v1/telemetry/summary

Production Gateway Checklist
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before releasing an LLM Gateway to production traffic, confirm that:

* Every request is stamped with a unique trace ID and logged to a durable store.
* Exact match caching is enabled with appropriate time-to-live (TTL) expiration.
* Model fallback logic includes exponential backoff with random jitter on HTTP 429.
* Per-team spending quotas and rate limits are enforced at the gateway boundary.
* Downstream API keys are vaulted securely and never exposed to client applications.
* The RAG Cost Advisor has read access to operational tables and rate cards.

Related Topics
--------------

* :ref:`production-rag` covers foundational RAG architecture and dual pipelines.
* :ref:`rag-online-retrieval` covers two-stage retrieval and context assembly.
* :ref:`vector-pipeline-mechanics` covers vector embeddings and similarity search algorithms.
* :doc:`operations` covers evaluation benchmarks, observability traces, and release checklists.
* :doc:`../roadmap` covers the complete 90-day curriculum for building and operating AI systems.

