.. _ai-engineer-roadmap:

AI Engineer Roadmap: 30-Day Practical Curriculum
================================================

.. figure:: assets/ai-engineer-roadmap-topic-map.svg
   :alt: A structured 4-week, 30-day curriculum progressing from Python API runtimes to token unit economics, grounded RAG with evaluation, and decoupled cloud deployment with proof-of-work portfolio deliverables.
   :align: center
   :width: 100%
   :class: topic-infographic

   A progressive 30-day engineering curriculum from Python API clients to cloud-deployed, evaluation-backed AI applications.

Overview
--------

Prompting a model through a consumer chatbot web interface is not AI engineering.
In technical interviews and production environments, candidates who only know how
to write prompts frequently struggle on the first engineering question: how to handle
network timeouts, manage secrets, calculate operational unit economics, mitigate
hallucinations with strict fallback bounds, or deploy a decoupled service to cloud
infrastructure.

An **AI Engineer** is a software engineer who builds, integrates, evaluates, and
deploys software systems that interface with foundation models, vector stores, and
external APIs to solve business problems predictably, securely, and cost-effectively.

This 30-day roadmap provides a structured, hands-on engineering curriculum divided
into four progressive weekly phases:

* **Week 1 (Days 1–7): Python Runtimes, HTTP Protocols, and Secure API Integration** —
  Master HTTP client runtimes, explicit timeouts, exponential backoff, JSON schema
  validation, and secret isolation with environment variable vaults.
* **Week 2 (Days 8–14): LLM APIs, Token Mechanics, and Unit Economics** —
  Understand Byte-Pair Encoding (BPE), prompt versus completion tokens, context window
  budgeting, and real-time financial cost calculation per query in local currencies.
* **Week 3 (Days 15–21): Grounded RAG, Citations, and the Evaluation Trap** —
  Build an end-to-end Retrieval-Augmented Generation pipeline over unstructured PDFs,
  enforce page-level citations, implement strict refusal fallbacks to block
  hallucinations, and benchmark accuracy with an automated 10-question evaluation suite.
* **Week 4 (Days 22–28): Decoupled Full-Stack Architecture and Cloud Deployment** —
  Architect a decoupled FastAPI backend and Streamlit frontend, containerize with
  Docker, and deploy to cloud PaaS with a public HTTPS endpoint.
* **Days 29–30: Proof-of-Work Over Certificates** —
  Consolidate deliverables into a portfolio that provides tangible signal to hiring
  teams: a live cloud URL, documented benchmark accuracy, calculated unit economics,
  and a clean, reproducible open-source repository.

Core Engineering Principles
---------------------------

Before writing code, adopt four foundational engineering principles that separate
production AI engineers from prompt consumers:

1. **Software Engineering Precedes AI:** An AI application is 90% software engineering
   (networking, authentication, data structures, concurrency, error handling, and
   deployment) and 10% model inference. Weak software fundamentals cannot be compensated
   for by clever prompting.
2. **Never Hardcode Secrets:** API keys and credentials must never exist in source code
   or version control. Always inject credentials through environment variables loaded
   from local ``.env`` vaults or cloud secret managers.
3. **Know Your Unit Economics:** Every API call incurs financial expense and latency.
   Track token usage for every request and compute the exact cost per query in operational
   currency before scaling traffic.
4. **Groundedness Over Guessing:** If retrieved document context does not contain the
   evidence needed to answer a query, the application must explicitly return a "Not Found"
   refusal rather than letting the model fabricate facts.

---

Week 1: Python Runtimes and API Integration
-------------------------------------------

The first week focuses on robust networking and client-side resilience. Production AI
applications continuously interact with remote inference endpoints over HTTP/REST and
WebSocket protocols.

HTTP Clients and Network Resilience
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When communicating with external model APIs, default client configurations can lead
to thread exhaustion and cascading failures:

* **Explicit Timeouts:** Never make an unbounded HTTP request. If a remote model
  provider experiences downtime or latency spikes, a request without an explicit timeout
  blocks indefinitely. Always enforce connect and read timeouts (for example, ``timeout=10.0``).
* **Exponential Backoff and Jitter:** Handle HTTP 429 (Rate Limit Exceeded) and HTTP 5xx
  (Server Errors) by retrying with exponential backoff and randomized jitter to prevent
  thundering herd problems.
* **Connection Pooling:** Reuse TCP connections with persistent sessions (using
  ``requests.Session()`` or ``httpx.AsyncClient()``) to eliminate repeated TLS handshake
  latencies.

JSON Serialization and Schema Validation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Model providers exchange structured JSON payloads. Manual dictionary indexing
(``data["choices"][0]["message"]["content"]``) is brittle and prone to runtime
``KeyError`` crashes.

Use Pydantic to enforce strict data contracts on both outgoing requests and incoming
responses:

.. code-block:: python

   import os
   from typing import Optional
   import requests
   from pydantic import BaseModel, Field
   from dotenv import load_dotenv

   # Load secrets securely from .env vault (never commit .env to Git)
   load_dotenv()

   class ModelRequest(BaseModel):
       model: str = "gemini-2.5-flash"
       prompt: str = Field(..., min_length=1)
       temperature: float = Field(default=0.2, ge=0.0, le=2.0)
       max_tokens: int = Field(default=512, gt=0)

   class TokenUsage(BaseModel):
       prompt_tokens: int
       completion_tokens: int
       total_tokens: int

   class ModelResponse(BaseModel):
       content: str
       usage: TokenUsage
       finish_reason: Optional[str] = None

   def execute_resilient_request(payload: ModelRequest) -> ModelResponse:
       api_key = os.getenv("LLM_API_KEY")
       if not api_key:
           raise ValueError("Missing LLM_API_KEY in environment variables.")

       url = os.getenv("LLM_API_URL", "https://api.example.com/v1/chat/completions")
       headers = {
           "Authorization": f"Bearer {api_key}",
           "Content-Type": "application/json",
       }

       try:
           response = requests.post(
               url,
               headers=headers,
               json=payload.model_dump(),
               timeout=(3.05, 15.0),  # (connect timeout, read timeout)
           )
           response.raise_for_status()
           data = response.json()

           return ModelResponse(
               content=data["choices"][0]["message"]["content"],
               usage=TokenUsage(**data["usage"]),
               finish_reason=data["choices"][0].get("finish_reason"),
           )
       except requests.exceptions.Timeout:
           raise RuntimeError("Inference request timed out after 15 seconds.")
       except requests.exceptions.HTTPError as exc:
           raise RuntimeError(f"HTTP error from model provider: {exc.response.status_code}")

Secrets Hygiene: The .env Vault
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Leaking API keys on GitHub is one of the most common mistakes made by junior developers.
Automated bots scrape public repositories within seconds of commit pushes, resulting in
compromised credentials and runaway billing.

1. Create a local ``.env`` file:

   .. code-block:: bash

      LLM_API_KEY="sk-proj-your-actual-secret-key"
      DATABASE_URL="postgresql://user:password@localhost:5432/app"

2. Ensure ``.env`` is present in your repository's ``.gitignore`` file:

   .. code-block:: text

      # Version control ignore list
      .env
      .env.local
      *.key
      __pycache__/

3. Commit a sanitized ``.env.example`` template to guide collaborators:

   .. code-block:: bash

      # Template: copy to .env and supply actual values
      LLM_API_KEY="your-api-key-here"
      DATABASE_URL="postgresql://user:password@localhost:5432/dbname"

---

Week 2: LLM APIs, Token Mechanics, and Unit Economics
-----------------------------------------------------

Language models do not read characters or words directly; they process discrete tokens
generated through Byte-Pair Encoding (BPE). Understanding token economics is critical
for managing context windows and production operating costs.

.. figure:: assets/llm-api-token-unit-economics.svg
   :alt: Diagram illustrating client secret injection, Byte-Pair Encoding tokenization, input and output token division, and real-time per-call financial cost computation in USD and local currency.
   :align: center
   :width: 100%
   :class: topic-infographic

   LLM requests split into prompt and completion tokens, each billed at different unit rates.

Tokenization and Context Window Constraints
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every model has a fixed maximum context window (e.g., 8,192 tokens, 128,000 tokens,
or 1,000,000 tokens) that must accommodate both input prompts and generated responses:

* **Input (Prompt) Tokens:** Includes the system instructions, developer guidelines,
  retrieved reference documents, conversational history, and the user's current question.
* **Output (Completion) Tokens:** The tokens autoregressively generated by the model.
  Generating output tokens requires continuous GPU memory bandwidth and computation, making
  output tokens 3x to 4x more expensive than input tokens.
* **Token-to-Word Rule of Thumb:** In English, 1,000 tokens correspond to approximately
  750 words (or ~4 characters per token). For non-English languages or code, token density
  can be substantially higher.

The Unit Economics Equation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every production feature powered by an LLM must have a known unit economic profile.
Calculate the exact cost per invocation:

.. math::

   \text{Cost}_{\text{query}} = \left( \frac{T_{\text{in}}}{1{,}000{,}000} \times P_{\text{in}} \right) + \left( \frac{T_{\text{out}}}{1{,}000{,}000} \times P_{\text{out}} \right)

Where:

* :math:`T_{\text{in}}` = Number of prompt/input tokens.
* :math:`T_{\text{out}}` = Number of completion/output tokens.
* :math:`P_{\text{in}}` = Price per 1,000,000 input tokens in USD.
* :math:`P_{\text{out}}` = Price per 1,000,000 output tokens in USD.

To maintain visibility for engineering budgets, convert the cost to your operational
currency (e.g., Indian Rupee INR ₹, Euro €, British Pound £):

.. list-table:: Unit Cost Calculation Example (Representative Modern Tier)
   :header-rows: 1
   :widths: 20 20 30 30

   * - Token Category
     - Count
     - Pricing Rate (per 1M)
     - Calculated Cost (USD)
   * - Prompt (Input)
     - 1,240 tokens
     - $0.150 / 1M tokens
     - $0.000186
   * - Completion (Output)
     - 310 tokens
     - $0.600 / 1M tokens
     - $0.000186
   * - **Total Per Query**
     - **1,550 tokens**
     - **Combined Tier**
     - **$0.000372 (~₹0.0322)**

Instrumenting Cost and Latency Logging
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Integrate real-time financial tracking into every model call:

.. code-block:: python

   import time
   from dataclasses import dataclass

   USD_TO_INR_RATE = 86.50  # Exchange rate multiplier

   @dataclass
   class CostMetrics:
       prompt_tokens: int
       completion_tokens: int
       total_tokens: int
       cost_usd: float
       cost_inr: float
       latency_ms: float

   def calculate_query_cost(
       prompt_tokens: int,
       completion_tokens: int,
       price_in_per_million: float = 0.15,
       price_out_per_million: float = 0.60,
       latency_ms: float = 0.0,
   ) -> CostMetrics:
       cost_in = (prompt_tokens / 1_000_000) * price_in_per_million
       cost_out = (completion_tokens / 1_000_000) * price_out_per_million
       total_usd = cost_in + cost_out
       total_inr = total_usd * USD_TO_INR_RATE

       metrics = CostMetrics(
           prompt_tokens=prompt_tokens,
           completion_tokens=completion_tokens,
           total_tokens=prompt_tokens + completion_tokens,
           cost_usd=round(total_usd, 6),
           cost_inr=round(total_inr, 4),
           latency_ms=round(latency_ms, 2),
       )

       # Print telemetry log on each execution
       print(
           f"[TELEMETRY] Tokens: {metrics.total_tokens} (In: {metrics.prompt_tokens}, Out: {metrics.completion_tokens}) | "
           f"Cost: ${metrics.cost_usd:.6f} (₹{metrics.cost_inr:.4f}) | Latency: {metrics.latency_ms}ms"
       )
       return metrics

---

Week 3: Grounded RAG, Citations, and the Evaluation Trap
--------------------------------------------------------

Retrieval-Augmented Generation (RAG) grounds language model outputs in private domain
documents, such as organizational PDFs, technical manuals, or customer support archives.
However, building a prototype that retrieves text is simple; building a grounded system
that avoids hallucinations and measures accuracy requires deliberate engineering.

.. figure:: assets/rag-citation-and-evaluation-loop.svg
   :alt: Diagram showing the complete RAG lifecycle: PDF parsing, chunking with page metadata, vector embedding retrieval, strict groundedness verification to block hallucinations, exact page citation generation, and a 10-question evaluation test suite.
   :align: center
   :width: 100%
   :class: topic-infographic

   A complete RAG architecture combines document chunking, citation-backed generation, refusal fallbacks, and benchmark evaluation.

Document Parsing and Semantic Chunking
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Unstructured documents cannot be passed directly into vector databases as raw text.
They must be parsed into granular semantic passages:

1. **Text Extraction with Page Tracking:** Use libraries such as ``pypdf`` or
   ``pdfplumber`` to extract text while explicitly recording the originating page number
   and document filename:

   .. code-block:: python

      from pypdf import PdfReader

      def extract_pdf_pages(file_path: str):
          reader = PdfReader(file_path)
          pages = []
          for idx, page in enumerate(reader.pages):
              text = page.extract_text() or ""
              if text.strip():
                  pages.append({"page_number": idx + 1, "text": text})
          return pages

2. **Chunking Strategy:** Split document text into bounded chunks (typically 400–600 tokens)
   with a 10–20% sliding window overlap. Overlap prevents critical semantic context from
   being severed across chunk boundaries.
3. **Metadata Attachment:** Every chunk must retain its metadata dictionary:
   ``{"source": "annual_report.pdf", "page": 14, "chunk_id": "chunk_042"}``. Without
   metadata, source citations cannot be traced back to original pages.

Vector Embeddings and Similarity Search
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pass each text chunk through an embedding model to generate dense numerical vectors
(e.g., 768 or 1,536 dimensions). Store vectors alongside metadata in a local vector
index (such as FAISS or Chroma):

* **Embedding Query:** When a user asks a question, compute the embedding vector for the
  question using the identical embedding model.
* **Top-k Cosine Similarity:** Retrieve the top-:math:`k` (e.g., :math:`k=3` or :math:`k=5`)
  chunks whose vectors have the highest cosine similarity to the query vector.
* **Context Assembly:** Format the retrieved passages into an augmented prompt with
  explicit page markers.

The Beginner Trap: Hallucination Prevention
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The most critical trap in AI engineering is allowing the model to fabricate answers
when the retrieved context does not contain the necessary information.

A naive prompt causes the model to guess based on pre-training weights, producing
hallucinations that sound authoritative but are factually wrong.

To prevent hallucinations, enforce a strict system refusal instruction:

.. code-block:: text

   You are a factual document assistant. You must answer the user's question STRICTLY
   using the provided context snippets below.

   RULES:
   1. If the provided context does NOT contain the direct answer, reply EXACTLY with:
      "The requested information was not found in the uploaded documents."
   2. Do NOT extrapolate, assume, or use external knowledge.
   3. Every factual claim you make MUST cite its source page in brackets, e.g., [Page 14].

   CONTEXT:
   [Document: handbook.pdf, Page 4]
   Our remote work policy permits employees to work outside the office up to 2 days per week.

   [Document: handbook.pdf, Page 12]
   Health insurance coverage begins on the first calendar day of the month following 30 days of employment.

   QUESTION:
   What is the company's annual education reimbursement budget?

   RESPONSE:
   The requested information was not found in the uploaded documents.

Quantitative Evaluation Benchmark
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Never evaluate a RAG application solely by asking two manual questions in a chat interface.
Create an automated test suite containing at least 10 ground-truth questions representing
real-world distribution:

* **Direct Factual Questions (5–6 tests):** Answers clearly present on single pages.
* **Cross-Page Synthesis Questions (2–3 tests):** Answers requiring context from multiple
  separate pages.
* **Out-of-Domain Trick Questions (2 tests):** Questions whose answers are deliberately
  absent from the document. The model passes only if it refuses to answer.

Calculate the system's empirical accuracy score:

.. math::

   \text{Accuracy} = \frac{N_{\text{correct responses}}}{N_{\text{total evaluation questions}}}

.. code-block:: python

   def evaluate_rag_pipeline(eval_dataset, rag_query_fn):
       passed = 0
       for item in eval_dataset:
           question = item["question"]
           expected_answer = item["expected_answer"]
           is_out_of_domain = item.get("should_refuse", False)

           response = rag_query_fn(question)

           if is_out_of_domain:
               # Must refuse
               if "not found" in response.lower():
                   passed += 1
           else:
               # Must contain ground-truth keywords and cite page
               if item["keyword"].lower() in response.lower() and f"[Page {item['page']}]" in response:
                   passed += 1

       score = (passed / len(eval_dataset)) * 10
       print(f"[EVALUATION SCORE] Accuracy: {passed}/{len(eval_dataset)} ({score:.1f}/10)")
       return score

---

Week 4: Decoupled Architecture and Cloud Deployment
---------------------------------------------------

A project running exclusively on a local laptop (``localhost:8000``) is not yet a
production system. Week 4 focuses on decoupling the application into a scalable REST
API service and an interactive user client, then deploying the system to public cloud
infrastructure.

.. figure:: assets/ai-production-deployment-stack.svg
   :alt: Architectural diagram illustrating a decoupled Streamlit frontend and FastAPI backend hosted on cloud PaaS with public HTTPS access, health checks, and the four proof-of-work portfolio deliverables.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decoupling the API backend from the UI client allows independent scaling, containerization, and public cloud deployment.

Decoupled System Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Separate the system into two distinct architectural layers:

1. **Backend REST Service (FastAPI):**

   * Exposes clean REST endpoints (``POST /api/v1/query``, ``POST /api/v1/upload``).
   * Manages document parsing, vector indexing, retrieval, and LLM orchestration.
   * Provides health check probes (``GET /health``) and operational metrics (``GET /metrics``).
   * Configured with CORS middleware to allow cross-origin requests from the web frontend.

2. **Frontend User Client (Streamlit):**

   * Provides a clean interface for drag-and-drop document uploads and conversational chat.
   * Renders streaming text responses, interactive citation drawers, and real-time query
     cost meters.
   * Calls the FastAPI backend asynchronously over HTTP.

FastAPI Backend Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from fastapi import FastAPI, HTTPException, UploadFile, File
   from fastapi.middleware.cors import CORSMiddleware
   from pydantic import BaseModel
   from typing import List, Optional

   app = FastAPI(title="Grounded Document Q&A API", version="1.0.0")

   # Enable CORS for decoupled frontend
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["*"],
       allow_credentials=True,
       allow_methods=["*"],
       allow_headers=["*"],
   )

   class QueryRequest(BaseModel):
       question: str
       top_k: int = 3

   class Citation(BaseModel):
       document: str
       page: int
       snippet: str

   class QueryResponse(BaseModel):
       answer: str
       citations: List[Citation]
       prompt_tokens: int
       completion_tokens: int
       cost_usd: float

   @app.get("/health")
   def health_check():
       return {"status": "healthy", "service": "rag-backend"}

   @app.post("/api/v1/query", response_model=QueryResponse)
   async def handle_query(request: QueryRequest):
       if not request.question.strip():
           raise HTTPException(status_code=400, detail="Question cannot be empty.")

       # Execute retrieval and model synthesis (implementation details from Week 3)
       # ...
       return QueryResponse(
           answer="Health insurance starts after 30 days of employment [Page 12].",
           citations=[Citation(document="handbook.pdf", page=12, snippet="coverage begins on...")],
           prompt_tokens=850,
           completion_tokens=45,
           cost_usd=0.000155,
       )

Containerization and Cloud Deployment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deploy the service to cloud container platforms (such as Render, Railway, or Hugging Face
Spaces) using a multi-stage Docker container:

.. code-block:: dockerfile

   # Dockerfile
   FROM python:3.11-slim

   WORKDIR /app

   # Install dependencies
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   # Copy application code
   COPY . .

   # Expose FastAPI default port
   EXPOSE 8000

   # Run with production ASGI server
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

Why Localhost is Not Enough
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deploying an application to a public cloud URL (``https://your-app.onrender.com``)
demonstrates critical capabilities that local execution cannot prove:

* **Environment Variable Management:** Verifies that credentials are injected through
  cloud runtime secrets rather than reading hardcoded local paths.
* **Network and Dependency Isolation:** Proves that the service runs in an isolated,
  reproducible Linux container without relying on undocumented local dependencies.
* **Public Accessibility:** Allows technical interviewers, colleagues, and users to
  test the application directly on their own devices without cloning repositories or
  installing runtimes.

---

Days 29–30: Proof-of-Work Over Certificates
-------------------------------------------

Generic certificates of completion from online course platforms carry negligible signal
in technical hiring. They prove only that video lectures were played, not that an engineer
can architect resilient systems, manage operational expenses, or diagnose production bugs.

The Four Pillars of Engineering Proof-of-Work
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When interviewing for AI engineering roles or presenting work to clients, demonstrate
competence through four concrete deliverables:

1. **A Live, Publicly Accessible Link:** A deployed application URL
   (``https://rag-app.streamlit.app`` backed by ``https://api-rag.onrender.com``) that
   interviewers can interact with live during technical discussions.
2. **An Empirical Benchmark Scorecard:** Documented evaluation results showing quantitative
   accuracy (e.g., 9/10 accuracy score), citation precision, and zero hallucinations on
   out-of-domain test queries.
3. **Calculated Unit Economics:** A clear breakdown of the cost per query (e.g., $0.00037 /
   ₹0.032 per question) and p50/p95 latency metrics, demonstrating commercial awareness.
4. **A Production-Ready Codebase:** A clean GitHub repository containing a comprehensive
   ``README.md``, system architecture diagrams, a sanitized ``.env.example``, automated
   test scripts, and a reproducible ``Dockerfile``.

Technical Interview Architecture Defense
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Be prepared to defend your design decisions against common technical interview questions:

* **"How do you handle API rate limits during traffic spikes?"**
  Explain your use of exponential backoff with jitter, client-side token bucket rate
  limiters, and background task queues (e.g., Celery or Redis Streams) to decouple user
  requests from synchronous model calls.
* **"How do you prevent the model from hallucinating customer data?"**
  Describe your strict prompt refusal bounding rules, grounding citations to exact page
  numbers, temperature reduction (:math:`\text{temperature} = 0.0`), and your automated
  evaluation test suite with negative control cases.
* **"How would you scale this RAG pipeline from 10 PDFs to 100,000 PDFs?"**
  Explain transitioning from in-memory vector indices (FAISS flat index) to scalable
  distributed vector databases (pgvector with HNSW indexing, Qdrant, or Pinecone),
  implementing hybrid search (dense vector embeddings combined with sparse BM25 keyword
  filtering), and applying cross-encoder reranking.

---

30-Day Step-by-Step Curriculum Matrix
-------------------------------------

Follow this day-by-day progression to complete the curriculum:

.. list-table:: 30-Day AI Engineer Implementation Roadmap
   :header-rows: 1
   :class: wrapped-table
   :widths: 12 28 35 25

   * - Day
     - Focus Area
     - Key Concepts & Tasks
     - Verification Deliverable
   * - **Day 1**
     - Python Environment Setup
     - Virtual environments, dependency pinning with ``requirements.txt``, Git initialization.
     - Working repo with strict ``.gitignore``.
   * - **Day 2**
     - HTTP Client Runtimes
     - ``requests``, ``httpx``, session management, connect and read timeouts.
     - Python script fetching public REST API with timeout.
   * - **Day 3**
     - JSON & Pydantic
     - Structured JSON deserialization, Pydantic data models, type enforcement.
     - Validated schema models handling edge-case payloads.
   * - **Day 4**
     - Secrets Hygiene
     - ``.env`` vaults, ``python-dotenv``, sanitizing ``.env.example`` templates.
     - Secrets loaded from OS environment; zero keys in Git.
   * - **Day 5**
     - Error & Retry Handling
     - Status code checks, backoff logic on HTTP 429, retry strategies.
     - Resilient caller surviving simulated 500 errors.
   * - **Days 6–7**
     - **Milestone 1 Review**
     - Build a resilient CLI client consuming an external REST API.
     - **Deliverable: Resilient CLI Tool.**
   * - **Day 8**
     - Tokenization Mechanics
     - Byte-Pair Encoding (BPE), subword tokens, token counts via ``tiktoken``.
     - Script measuring prompt vs completion token lengths.
   * - **Day 9**
     - LLM API Client Integration
     - SDK and raw HTTP calls, temperature sampling, streaming responses.
     - Working model integration with streaming output.
   * - **Day 10**
     - Context Window Budgeting
     - Calculating token budgets across system prompt, history, and user input.
     - Context trimmer enforcing maximum token boundaries.
   * - **Day 11**
     - Cost Calculation Formula
     - Pricing formulas, prompt vs completion token multipliers, local currency conversion.
     - Exact USD and INR ₹ calculation per request.
   * - **Day 12**
     - Telemetry & APM Logging
     - Structured logging of tokens, costs, and latency on every call.
     - Console and logfile telemetry emitter.
   * - **Days 13–14**
     - **Milestone 2 Review**
     - Build a cost-instrumented LLM wrapper CLI.
     - **Deliverable: Cost-Instrumented LLM Caller.**
   * - **Day 15**
     - PDF Ingestion & Parsing
     - Text extraction with ``pypdf``, page number indexing, handling whitespace.
     - Parser producing structured page dictionaries.
   * - **Day 16**
     - Text Chunking Strategies
     - Sliding window chunking, token overlap, attaching metadata tags.
     - Chunk generator preserving page numbers.
   * - **Day 17**
     - Vector Embeddings
     - Dense embedding generation, vector dimensionality, cosine similarity math.
     - Vector embeddings generated for all document chunks.
   * - **Day 18**
     - Vector Store Indexing
     - FAISS / Chroma indexing, similarity search, Top-:math:`k` retrieval.
     - Search query returning relevant document passages.
   * - **Day 19**
     - Citation Grounding
     - Augmented prompt assembly, injecting page markers, strict output rules.
     - Model answers containing exact ``[Page X]`` citations.
   * - **Day 20**
     - Hallucination Trap Defense
     - Strict "Not Found" refusal rule when context lacks evidence.
     - Negative test query successfully returning refusal.
   * - **Day 21**
     - **Milestone 3 Review**
     - Build 10-question evaluation benchmark suite and measure accuracy.
     - **Deliverable: Grounded RAG with 9+/10 Eval Score.**
   * - **Day 22**
     - FastAPI Foundations
     - Route handlers, Pydantic request/response models, CORS configuration.
     - Working local FastAPI server on ``/health``.
   * - **Day 23**
     - Query & Upload Endpoints
     - Wire PDF upload and RAG search into asynchronous FastAPI routes.
     - Verified ``POST /api/v1/query`` endpoint returning JSON.
   * - **Day 24**
     - Streamlit Frontend
     - Streamlit web UI, file uploader component, interactive chat thread.
     - Working local web client communicating with FastAPI.
   * - **Day 25**
     - Citation & Cost Meters
     - Render expandable citation cards and real-time query cost gauges in UI.
     - Frontend displaying source snippets and ₹ cost per question.
   * - **Day 26**
     - Docker Containerization
     - Multi-stage Dockerfile, dependency caching, environment configuration.
     - Container building and executing cleanly locally.
   * - **Day 27**
     - Cloud PaaS Deployment
     - Deploy service to Render or Railway, configure cloud secret variables.
     - Public HTTPS URL serving live application.
   * - **Day 28**
     - **Milestone 4 Review**
     - End-to-end integration testing on live cloud URL.
     - **Deliverable: Live Public Application.**
   * - **Day 29**
     - Documentation & Repository
     - Comprehensive ``README.md``, architectural diagram, setup instructions.
     - Polished GitHub repository ready for review.
   * - **Day 30**
     - **Capstone Portfolio**
     - Package live URL, benchmark score, unit cost, and codebase for interviews.
     - **Deliverable: 4-Pillar Proof-of-Work Portfolio.**

---

Related Topics
--------------

* :doc:`ai_paradigms` — Understand the spectrum from rule engines to autonomous agents.
* :doc:`ai_engineering_concepts/index` — Core deep-dive into model fundamentals, context state, and output reliability.
* :doc:`prompt_engineering` — Systematic prompt frameworks (ART, CO-STAR) and context preparation.
* :doc:`practical_ai_workflows` — From prompt to product with verification gates.
* :doc:`vector_database/index` — Vector indexing algorithms, distance metrics, and storage trade-offs.
* :doc:`production_rag/index` — Production ingestion pipelines, hybrid retrieval, and monitoring.
* :doc:`production_rag/llm_gateway` — Centralized LLM gateway telemetry, exact and semantic caching, model routing, and token optimization.
* :doc:`agentic_rag` — Multi-step retrieval and reflection loops for complex reasoning.
* :doc:`agents` — Autonomous agent architectures, tool execution loops, and human-in-the-loop patterns.
* :doc:`../backend/fastapi/index` — Production REST API engineering with FastAPI.
* :doc:`../devops/docker` — Containerization workflows and Dockerfile optimization.
