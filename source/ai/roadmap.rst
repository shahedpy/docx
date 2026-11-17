.. _ai-engineer-roadmap:

AI Engineer Roadmap
===================

.. figure:: assets/ai-engineer-roadmap-topic-map.svg
   :alt: A comprehensive 6-phase, 90-day AI Engineer curriculum progressing from software engineering foundations to machine learning and deep learning, LLM engineering, agentic AI, evaluation benchmarks, and cloud deployment with system design.
   :align: center
   :width: 100%
   :class: topic-infographic

   A progressive 6-phase, 90-day engineering curriculum from software foundations to production AI systems.

Overview
--------

Prompting a model through a consumer chatbot web interface is not AI engineering.
Production AI systems require robust software foundations: handling network timeouts,
validating data contracts, calculating operational unit economics, eliminating
unsupported hallucinations, orchestrating autonomous reasoning loops, and deploying
decoupled services to scalable cloud infrastructure.

An **AI Engineer** is a software engineer who builds, evaluates, secures, and
deploys software systems that interface with foundation models, vector stores,
custom machine learning pipelines, and external APIs to solve business problems
predictably, securely, and cost-effectively.

This comprehensive 90-day roadmap provides a structured, hands-on engineering curriculum
organized into six progressive phases:

* **Phase 1 (Days 1–15): Software Engineering Foundations** —
  Master Python OOP, data structures, algorithms, asynchronous programming with asyncio,
  Git collaboration, Linux command-line operations, SQL relational modeling, and REST APIs.
* **Phase 2 (Days 16–30): Machine Learning & Deep Learning** —
  Understand linear algebra, probability, loss functions, PyTorch tensors, autograd,
  training vs. inference loops, GPU computing, and transformer multi-head self-attention.
* **Phase 3 (Days 31–45): LLM Engineering & Retrieval** —
  Integrate foundation model APIs, master prompt engineering, enforce structured JSON
  outputs, compute token unit economics, implement dense vector retrieval (RAG) with
  page citations, and explore parameter-efficient fine-tuning (LoRA/QLoRA).
* **Phase 4 (Days 46–60): Agentic Artificial Intelligence** —
  Architect autonomous perception-reasoning-action loops, implement the ReAct pattern,
  manage short-term and long-term memory, connect external tools via Model Context Protocol (MCP),
  and orchestrate multi-agent collaboration with human-in-the-loop safety controls.
* **Phase 5 (Days 61–75): AI Evaluation & Production** —
  Build automated evaluation suites, design LLM-as-a-judge scoring rubrics, detect and
  mitigate hallucinations, enforce input/output guardrails, and instrument OpenTelemetry
  tracing for latency (TTFT) and token spend.
* **Phase 6 (Days 76–90): Deployment & System Design** —
  Containerize services with Docker, manage Kubernetes autoscaling (HPA), serve models
  with high-throughput engines (vLLM, Ollama), implement caching and message queues, defend
  against prompt injections, and master end-to-end AI system design.

.. container:: start-here

   * **Code Every Day**: Complete the 18 milestone portfolio projects across all six phases.
   * **Measure Everything**: Track latency (p50/p95), token counts, and cost per query before scaling.
   * **Ground Every Output**: Eliminate hallucinations using strict refusal fallbacks and page citations.
   * **Ship to the Cloud**: Deploy services with public HTTPS URLs rather than leaving them on localhost.

Core Engineering Principles
---------------------------

Before writing code, adopt five foundational engineering principles that separate
production AI engineers from prompt consumers:

1. **Software Engineering Precedes AI:** An AI application is 90% software engineering
   (networking, authentication, data modeling, concurrency, error handling, CI/CD, and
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
5. **Evaluation Drives Architecture:** Never evaluate an AI system by casually chatting with
   it. Build automated, reproducible benchmark test suites with ground-truth test cases and
   track empirical accuracy across code revisions.

---

Phase 1: Software Engineering Foundations (Days 1–15)
-----------------------------------------------------

Production AI applications continuously interact with remote inference endpoints, relational
databases, and external data sources. A solid software engineering foundation ensures your
applications are maintainable, testable, and resilient under failure.

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **Python Programming & OOP:** Python data models, type hints, dataclasses, object-oriented
  architecture (encapsulation, inheritance, polymorphism), and module packaging.
* **Data Structures & Algorithms:** Arrays, hash maps, queues, stacks, trees, graphs,
  sorting algorithms, and Big-O computational complexity.
* **Git & GitHub Workflows:** Branching strategies, pull requests, resolving merge conflicts,
  commit hygiene, and GitHub Actions basics.
* **APIs & REST Architecture:** HTTP methods (GET, POST, PUT, DELETE), status codes (2xx, 4xx, 5xx),
  request/response headers, JSON serialization, and Pydantic validation contracts.
* **SQL & Relational Databases:** Schema design, primary and foreign keys, indexing strategies,
  table joins, and ACID transactional guarantees using PostgreSQL or SQLite.
* **Linux & Command Line:** Bash scripting, process management (ps, kill), file permissions (chmod),
  SSH access, piping, and text processing (grep, awk, curl).
* **Testing & Debugging:** Unit testing with ``pytest``, test fixtures, mocking external API calls,
  and interactive debugging with ``pdb``.
* **Python Virtual Environments:** Dependency isolation using ``venv``, pinning packages in
  ``requirements.txt``, and modern dependency management with Poetry.
* **Asynchronous Programming:** Python ``asyncio``, event loops, coroutines, tasks, and
  concurrent network I/O with ``httpx.AsyncClient``.

Network Resilience & Pydantic Data Contracts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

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

Phase 1 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **AI-Powered Personal Finance API:** A RESTful backend that accepts financial transactions,
   categorizes spending into budget buckets, and computes statistical summaries.
2. **Async Web Scraping & Data Extraction Tool:** A high-throughput scraper using ``httpx``
   and ``BeautifulSoup`` that extracts structured articles and handles rate limiting.
3. **Task Management API with FastAPI:** A production CRUD API with Pydantic request validation,
   relational SQLite/PostgreSQL persistence, and a suite of unit tests run with ``pytest``.

---

Phase 2: Machine Learning & Deep Learning (Days 16–30)
------------------------------------------------------

Understanding machine learning fundamentals gives AI engineers the intuition required to
diagnose why models fail, select appropriate loss functions, fine-tune models effectively,
and optimize inference serving on specialized hardware.

.. figure:: assets/ml-deep-learning-pipeline.svg
   :alt: Diagram illustrating the deep learning lifecycle from PyTorch training loops and backpropagation to the transformer multi-head self-attention core and GPU inference serving.
   :align: center
   :width: 100%
   :class: topic-infographic

   Deep learning workflows contrast training loops (backward pass) with low-latency GPU inference serving (forward pass only).

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **Linear Algebra & Vector Math:** Matrix multiplication, dot products, vector norms,
  projections, and high-dimensional vector spaces.
* **Probability & Statistics:** Probability distributions (Normal, Bernoulli), Bayes' theorem,
  expectation, variance, and standard deviation.
* **Machine Learning Fundamentals:** Bias-variance tradeoff, underfitting vs. overfitting,
  k-fold cross-validation, and L1 (Lasso) / L2 (Ridge) regularization.
* **Supervised & Unsupervised Algorithms:** Linear/logistic regression, decision trees,
  Random Forests, Gradient Boosting (XGBoost), k-Means clustering, and PCA dimensionality reduction.
* **Feature Engineering:** Handling missing values, one-hot encoding, feature scaling (StandardScaler,
  MinMaxScaler), and outlier detection.
* **Neural Networks & Backpropagation:** Perceptrons, multi-layer perceptrons (MLPs), activation
  functions (ReLU, GELU, Sigmoid), computational graphs, and chain rule gradient derivation.
* **Transformers & Self-Attention:** The transformer architecture, scaled dot-product attention,
  multi-head attention, positional encoding, and residual connections.
* **PyTorch Runtimes:** Tensors, autograd engine (``loss.backward()``), ``nn.Module`` architecture,
  custom ``Dataset`` and ``DataLoader`` implementations, and the AdamW optimizer.
* **Training vs. Inference Serving:** Memory footprints during training (activations + gradients)
  versus inference (forward pass only), weight checkpointing (``.safetensors``), and quantization.
* **Model Evaluation Metrics:** Accuracy, Precision, Recall, F1-Score, ROC-AUC curve, and confusion
  matrices for balanced vs. imbalanced datasets.
* **GPU Computing & Acceleration:** CUDA fundamentals, NVIDIA Tensor Cores, batch sizing, VRAM
  budgeting, and mixed-precision training (FP16 / BF16).

PyTorch Training Loop Mechanics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every neural network model trains through an iterative four-step optimization cycle:

.. code-block:: python

   import torch
   import torch.nn as nn
   from torch.utils.data import DataLoader, TensorDataset

   # 1. Define modular neural network architecture
   class SimpleClassifier(nn.Module):
       def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):
           super().__init__()
           self.network = nn.Sequential(
               nn.Linear(input_dim, hidden_dim),
               nn.ReLU(),
               nn.Dropout(p=0.2),
               nn.Linear(hidden_dim, num_classes)
           )

       def forward(self, x: torch.Tensor) -> torch.Tensor:
           return self.network(x)

   # 2. Setup synthetic data, loss function, and optimizer
   features = torch.randn(1000, 32)
   labels = torch.randint(0, 2, (1000,))
   dataset = TensorDataset(features, labels)
   dataloader = DataLoader(dataset, batch_size=32, shuffle=True)

   model = SimpleClassifier(input_dim=32, hidden_dim=64, num_classes=2)
   criterion = nn.CrossEntropyLoss()
   optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-2)

   # 3. Standard training loop
   model.train()
   for epoch in range(5):
       total_loss = 0.0
       for batch_x, batch_y in dataloader:
           optimizer.zero_grad()               # Reset gradients from previous step
           predictions = model(batch_x)        # Forward pass
           loss = criterion(predictions, batch_y)  # Compute loss
           loss.backward()                     # Backward pass (autograd chain rule)
           optimizer.step()                    # Update model parameters
           total_loss += loss.item()

       avg_loss = total_loss / len(dataloader)
       print(f"Epoch {epoch + 1}: Loss = {avg_loss:.4f}")

Phase 2 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Real-Time Fraud Detection System:** A machine learning classification pipeline trained
   with scikit-learn/XGBoost that predicts fraudulent financial transactions on streaming data.
2. **PyTorch Image Classifier:** A convolutional or vision transformer model trained using
   transfer learning on a customized dataset with precision/recall evaluation.
3. **Recommendation Engine:** A collaborative filtering and matrix factorization system
   generating personalized item recommendations based on user interaction matrices.

---

Phase 3: LLM Engineering & Retrieval (Days 31–45)
-------------------------------------------------

Language models process discrete tokens generated through Byte-Pair Encoding (BPE).
Building production LLM applications requires mastering token economics, vector embeddings,
semantic retrieval (RAG), and hallucination mitigation.

.. figure:: assets/llm-api-token-unit-economics.svg
   :alt: Diagram illustrating client secret injection, Byte-Pair Encoding tokenization, input and output token division, and real-time per-call financial cost computation in USD and local currency.
   :align: center
   :width: 100%
   :class: topic-infographic

   LLM requests split into prompt and completion tokens, each billed at different unit rates.

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **LLM APIs & Runtimes:** Interacting with foundation models (Gemini, Claude, GPT), streaming
  tokens with server-sent events (SSE), temperature, and top-p sampling.
* **Prompt Engineering Frameworks:** System instructions, zero-shot/few-shot prompting,
  chain-of-thought (CoT), and structured role definition.
* **Structured Outputs:** Enforcing JSON mode, Pydantic schema validation, and tool function schemas.
* **Function Calling & Tool Use:** Declaring JSON tool definitions, executing function arguments,
  and handling multi-turn conversational tool execution.
* **Vector Embeddings:** Dense semantic vector representations, embedding models, dimensionalities
  (768, 1536, 3072), and cosine similarity vs. dot product distance metrics.
* **Vector Databases & Indices:** FAISS, Chroma, Qdrant, and pgvector; indexing algorithms including
  Inverted File Index (IVF) and Hierarchical Navigable Small World (HNSW) graphs.
* **Retrieval-Augmented Generation (RAG):** Ingestion pipelines, recursive character chunking,
  sliding window token overlap, and injecting contextual document snippets.
* **Hybrid Search & Reranking:** Combining BM25 keyword matching with dense vector similarity,
  Reciprocal Rank Fusion (RRF), and cross-encoder rerankers.
* **Context Window Budgeting:** Managing input token limits, sliding window conversational history,
  and context compression.
* **Fine-Tuning & LoRA:** Parameter-Efficient Fine-Tuning (PEFT), Low-Rank Adaptation (LoRA),
  QLoRA quantization, and dataset formatting for instruction tuning.

The Unit Economics Equation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every production feature powered by an LLM must have a known unit economic profile.
Calculate the exact cost per invocation:

.. math::

   \text{Cost}_{\text{query}} = \left( \frac{T_{\text{in}}}{1{,}000{,}000} \times P_{\text{in}} \right) + \left( \frac{T_{\text{out}}}{1{,}000{,}000} \times P_{\text{out}} \right)

Where :math:`T_{\text{in}}` is prompt tokens, :math:`T_{\text{out}}` is completion tokens,
and :math:`P` is price per million tokens.

.. figure:: assets/rag-citation-and-evaluation-loop.svg
   :alt: Diagram showing the complete RAG lifecycle: PDF parsing, chunking with page metadata, vector embedding retrieval, strict groundedness verification to block hallucinations, exact page citation generation, and a 10-question evaluation test suite.
   :align: center
   :width: 100%
   :class: topic-infographic

   A complete RAG architecture combines document chunking, citation-backed generation, refusal fallbacks, and benchmark evaluation.

Hallucination Defense: The Strict Refusal Fallback
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The most dangerous failure in AI engineering is allowing the model to fabricate answers
when the retrieved context lacks the necessary information. Enforce strict grounding:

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

   QUESTION:
   What is the company's annual education reimbursement budget?

   RESPONSE:
   The requested information was not found in the uploaded documents.

Phase 3 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **AI Research Assistant for PDF Documents:** A complete RAG pipeline that parses PDFs,
   chunks text with metadata, retrieves top-k passages, and outputs verified page citations.
2. **Codebase Q&A Application:** An application that parses Git repositories into Abstract
   Syntax Tree (AST) functional chunks and answers architectural questions with file line links.
3. **Semantic Search Engine:** A hybrid search engine combining vector embeddings with BM25
   keyword filtering and cross-encoder reranking over a product catalog.

---

Phase 4: Agentic Artificial Intelligence (Days 46–60)
-----------------------------------------------------

While traditional RAG systems execute a single retrieval step, autonomous AI agents
observe their environment, reason through intermediate thoughts, execute tools,
and adapt their trajectory dynamically.

.. figure:: assets/agentic-loop-react-mcp.svg
   :alt: Architecture diagram illustrating the autonomous agentic loop featuring short and long-term memory, the ReAct thought-action-observation reasoning cycle, Model Context Protocol integration, and human-in-the-loop safety controls.
   :align: center
   :width: 100%
   :class: topic-infographic

   Agentic AI loops cycle through thoughts, actions (tool calling), and observations until goals are completed.

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **AI Agent Architectures:** Perception-reasoning-action loops, cognitive architectures,
  and autonomous decision-making boundaries.
* **Tool Calling & Execution:** Schema declaration, structured parameter extraction, sandboxed
  tool execution, and automated error recovery.
* **The ReAct Pattern:** Synergizing Reasoning and Acting: cycling through Thought, Action,
  and Observation steps until task resolution.
* **Planning & Task Decomposition:** Plan-and-solve prompting, sub-task graphs, dependency
  tracking, and dynamic replanning on intermediate failure.
* **Agent Memory Systems:** Short-term working memory (in-context buffers) versus long-term
  episodic memory (vector databases for persistent user preferences and history).
* **Multi-Agent Systems:** Specialized worker roles, coordinator-dispatcher topologies,
  inter-agent communication, and debate-based consensus.
* **Model Context Protocol (MCP):** The open standard connecting LLMs to data sources,
  external APIs, and development environments via client-server JSON-RPC transports (stdio/SSE).
* **Human-in-the-Loop (HITL) Controls:** Interrupt gates requiring manual confirmation for
  destructive operations (e.g., database writes, financial transactions, sending emails).
* **Agent Frameworks & Orchestration:** State graph management, cycle handling, persistence,
  and checkpointing using frameworks like LangGraph or custom state machines.

The ReAct Reasoning Loop
~~~~~~~~~~~~~~~~~~~~~~~~

In the ReAct pattern, the model reasons about its current state before taking any action:

.. code-block:: python

   import json
   from typing import Dict, Any

   def execute_agent_step(goal: str, scratchpad: list, tool_registry: Dict[str, Any]) -> str:
       system_prompt = f"""You are an autonomous agent solving: {goal}
   Available Tools: {list(tool_registry.keys())}
   Respond in JSON with format:
   {{"thought": "reasoning step", "action": "tool_name", "action_input": {{...}}}}
   or {{"thought": "final deduction", "final_answer": "completed solution"}}
   """
       # In practice: Call LLM API with system_prompt and current scratchpad history
       # ...
       # Simulated response:
       action_payload = {
           "thought": "I need to query the database to find revenue figures for Q3.",
           "action": "run_sql",
           "action_input": {"query": "SELECT SUM(amount) FROM sales WHERE quarter = 'Q3';"}
       }

       if "final_answer" in action_payload:
           return action_payload["final_answer"]

       # Execute tool securely
       tool_name = action_payload["action"]
       tool_fn = tool_registry[tool_name]
       observation = tool_fn(**action_payload["action_input"])

       # Append step to scratchpad and recurse until finished
       scratchpad.append({
           "thought": action_payload["thought"],
           "action": tool_name,
           "observation": observation
       })
       return f"Observed: {observation}"

Phase 4 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Autonomous Data Analysis Agent:** An agent that takes raw CSV files, analyzes schema,
   writes and executes Python code in a secure sandbox, and returns generated visualization charts.
2. **AI Software Development Agent:** An automated bot that clones a repository branch, reads
   source files, modifies code, runs ``pytest``, and submits a GitHub Pull Request with a changelog.
3. **Multi-Agent Market Research System:** A multi-agent network where a coordinator delegates
   tasks to a web search agent, a summarizing agent, and a fact-checking agent to produce reports.

---

Phase 5: AI Evaluation & Production (Days 61–75)
------------------------------------------------

Deploying AI without systematic evaluation is flying blind. Phase 5 focuses on automating
evaluations in CI/CD, designing objective scoring rubrics, detecting hallucinations,
and instrumenting real-time observability.

.. figure:: assets/ai-evaluation-observability-loop.svg
   :alt: Diagram illustrating the continuous AI quality lifecycle from pre-deployment LLM-as-a-judge benchmarking and input/output guardrails to real-time OpenTelemetry tracing, latency profiling, and unit cost telemetry.
   :align: center
   :width: 100%
   :class: topic-infographic

   Continuous AI quality combines pre-deployment evaluation gates with real-time runtime guardrails and observability.

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **LLM Evaluation Methodologies:** Deterministic assertions (regex, JSON schema) versus
  model-based probabilistic evaluation; curated "golden" ground-truth test datasets.
* **Automated CI/CD Evaluation:** Integrating test suites into GitHub Actions to block pull
  requests when accuracy, latency, or refusal thresholds regress.
* **LLM-as-a-Judge:** Using capable foundation models to grade candidate responses using explicit
  rubrics, pairwise comparisons, and position-bias mitigation.
* **Failure Analysis & Error Taxonomy:** Classifying failures into retrieval errors, context
  overflow, reasoning breakdowns, formatting violations, and factual hallucinations.
* **Hallucination Detection:** Checking factual overlap between output claims and source
  context using natural language inference (NLI) entailment scoring.
* **Guardrails & Content Safety:** Enforcing input/output validation, PII redaction, topic
  restriction, and prompt injection defense using frameworks like NeMo Guardrails or Guardrails AI.
* **AI Observability & APM:** Request tracing with OpenTelemetry, span hierarchies (retrieval ->
  tool -> inference), and tracking Time-to-First-Token (TTFT) and generation throughput.
* **Cost & Latency Optimization:** Exact prompt hash caching, Redis vector semantic caching,
  token pruning, model routing, and speculative decoding.
* **Reliability & Error Handling:** Circuit breakers, exponential backoff with jitter, fallback
  model tiers, and graceful service degradation under outages.

Automated Evaluation Suite with LLM-as-a-Judge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Never evaluate an application by manually typing two queries into a chat box. Build automated
regression benchmarks:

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

Phase 5 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **LLM Evaluation Framework:** An automated benchmarking CLI that executes test datasets
   against multiple model versions, scores outputs with an LLM judge, and generates visual reports.
2. **AI Application Monitoring Dashboard:** An observability stack using OpenTelemetry and
   Grafana that tracks latency (p50/p95/p99), token consumption, error rates, and costs in real time.
3. **Automated Hallucination Detection System:** A standalone verification microservice that
   compares LLM answers against reference context snippets and scores groundedness before delivery.

---

Phase 6: Deployment & System Design (Days 76–90)
------------------------------------------------

A service running on your local laptop (``localhost:8000``) is not yet production software.
Phase 6 brings the entire stack together: containerizing applications, orchestrating
deployments with Kubernetes, serving high-throughput inference APIs, and architecting scalable systems.

.. figure:: assets/ai-production-deployment-stack.svg
   :alt: Architectural diagram illustrating a decoupled Streamlit frontend and FastAPI backend hosted on cloud PaaS with public HTTPS access, health checks, and the four proof-of-work portfolio deliverables.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decoupling the API backend from the UI client allows independent scaling, containerization, and public cloud deployment.

Curriculum: What to Learn
~~~~~~~~~~~~~~~~~~~~~~~~~

* **Docker & Containerization:** Multi-stage Docker builds, layer caching, minimal base images
  (distroless / alpine), and NVIDIA container toolkit for GPU passthrough.
* **Kubernetes Orchestration:** Pods, Deployments, Services, Ingress controllers, and Horizontal
  Pod Autoscaling (HPA) triggered by GPU metrics and request queues.
* **Continuous Integration & Delivery (CI/CD):** GitHub Actions workflows for automated linting,
  testing, Docker building, vulnerability scanning, and cloud deployment promotion.
* **Cloud Infrastructure Platforms:** Deploying containerized workloads to cloud providers
  (AWS ECS/EKS, GCP Cloud Run, Azure Container Apps, or Render/Railway PaaS).
* **High-Throughput Model Serving:** Serving open-source models with specialized runtimes
  (vLLM, TGI, Triton Inference Server, Ollama), PagedAttention, and continuous batching.
* **Distributed System Patterns:** Reverse proxies, API gateways, load balancers, stateless
  API replicas, and distributed rate limiting.
* **Caching & Message Queues:** In-memory caching with Redis, asynchronous task workers with
  Celery or Redis Streams, and event streaming with Kafka.
* **AI Security & Defensive Engineering:** Prompt injection defense (delimiters, system prompt
  hardening), data leakage prevention, secret vaults, and SSRF protection.
* **Scalability & System Design Framework:** Structuring end-to-end AI system architectures:
  calculating QPS capacity, storage requirements, GPU VRAM budgets, and availability SLAs.

Decoupled FastAPI Service Architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Separate your system into an asynchronous backend REST API and an independent frontend:

.. code-block:: python

   from fastapi import FastAPI, HTTPException
   from fastapi.middleware.cors import CORSMiddleware
   from pydantic import BaseModel
   from typing import List

   app = FastAPI(title="Production AI Inference Service", version="1.0.0")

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
       total_tokens: int
       cost_usd: float

   @app.get("/health")
   def health_check():
       return {"status": "healthy", "service": "ai-backend-v1"}

   @app.post("/api/v1/query", response_model=QueryResponse)
   async def handle_query(request: QueryRequest):
       if not request.question.strip():
           raise HTTPException(status_code=400, detail="Query cannot be empty.")

       # Execute RAG retrieval and model generation pipeline
       return QueryResponse(
           answer="Health insurance starts after 30 days of employment [Page 12].",
           citations=[Citation(document="handbook.pdf", page=12, snippet="Coverage begins on...")],
           total_tokens=420,
           cost_usd=0.000155,
       )

Multi-Stage Dockerfile
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: dockerfile

   # Build stage
   FROM python:3.11-slim AS builder
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir --user -r requirements.txt

   # Final runtime stage
   FROM python:3.11-slim
   WORKDIR /app
   COPY --from=builder /root/.local /root/.local
   COPY . .
   ENV PATH=/root/.local/bin:$PATH
   EXPOSE 8000
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

Phase 6 Deliverables: What to Build
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Cloud AI Application Deployment:** A decoupled FastAPI backend and Streamlit/React frontend
   deployed to cloud container infrastructure (Render, Railway, or AWS) with public HTTPS.
2. **Scalable AI Inference API:** A high-throughput inference wrapper service with rate limiting,
   connection pooling, and health probes that serves completions via vLLM or Ollama.
3. **End-to-End MLOps Pipeline:** A complete automated pipeline that ingests data, evaluates
   model quality, builds Docker containers, and deploys updates with zero downtime.

---

Days 89–90: Capstone Proof-of-Work Over Certificates
----------------------------------------------------

Generic course certificates carry negligible signal in engineering hiring. They prove only
that video lectures were played, not that an engineer can build reliable software, diagnose
distributed bugs, or manage cloud infrastructure budgets.

The Four Pillars of Engineering Proof-of-Work
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Document your 90-day engineering output with four tangible artifacts:

1. **A Live, Publicly Accessible Link:** A deployed application URL
   (``https://rag-app.streamlit.app`` backed by ``https://api-rag.onrender.com``) that
   interviewers and colleagues can test in real time.
2. **An Empirical Benchmark Scorecard:** Documented evaluation results proving quantitative
   accuracy (e.g., 95% eval score), citation precision, and zero hallucinations on trick queries.
3. **Calculated Unit Economics Profile:** A clear breakdown of token consumption, cost per
   query (e.g., $0.00037 per question), and p50/p95 latency metrics under load.
4. **A Production-Ready Codebase:** A clean GitHub repository containing architecture diagrams,
   a sanitized ``.env.example``, automated pytest suites, and a reproducible ``Dockerfile``.

Architecture Decisions and Trade-offs (Interview Defense Guide)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Be prepared to defend these core design choices in technical discussions:

* **API Rate Limits and Spike Handling:** Explain how you use exponential backoff with randomized
  jitter, token-bucket client rate limiters, and Celery/Redis asynchronous queues to prevent thread exhaustion.
* **Grounding vs. Hallucination Mitigation:** Detail your strict prompt refusal instructions,
  temperature reduction (:math:`\text{temperature} = 0.0`), page metadata tracking, and negative control test cases.
* **Vector Index Scaling:** Explain when to transition from in-memory flat indices (FAISS) to
  distributed vector databases (pgvector with HNSW indexing or Qdrant) and when to introduce hybrid search and reranking.
* **Cost Optimization Strategies:** Describe how exact prompt hash caching, Redis vector semantic
  caching, and tier downsampling (routing easy queries to lighter models) cut operating costs by 40–60%.

---

Comprehensive 90-Day Curriculum Matrix
--------------------------------------

Follow this day-by-day progression to complete the 90-day curriculum:

.. list-table:: 90-Day AI Engineer Implementation Roadmap
   :header-rows: 1
   :class: wrapped-table
   :widths: 15 25 35 25

   * - Phase & Days
     - Focus Area
     - Key Concepts & Topics
     - Verification Deliverable
   * - **Days 1–5**
     - Python, OOP & Git
     - Data models, classes, dataclasses, typing, Git branches, PRs, and Linux CLI.
     - GitHub repo with tests and strict ``.gitignore``.
   * - **Days 6–10**
     - Data Structures & SQL
     - Hash maps, trees, Big-O analysis, relational schemas, PostgreSQL joins, and ACID transactions.
     - Database schema with indexed query benchmarks.
   * - **Days 11–15**
     - REST APIs & Async
     - FastAPI, Pydantic schemas, ``httpx`` async client, explicit timeouts, and unit testing with pytest.
     - **Milestone 1:** AI Personal Finance API & Web Scraper.
   * - **Days 16–20**
     - Linear Algebra & ML
     - Vectors, matrices, dot products, probability, Bayes' theorem, bias-variance tradeoff, and scikit-learn.
     - Machine learning feature pipeline with cross-validation.
   * - **Days 21–25**
     - Neural Nets & PyTorch
     - Perceptrons, activation functions, autograd, backpropagation, and PyTorch training loops.
     - Working neural network classifier trained with AdamW.
   * - **Days 26–30**
     - Transformers & GPUs
     - Self-attention mechanism, multi-head attention, positional encoding, CUDA, and mixed-precision fp16.
     - **Milestone 2:** Real-Time Fraud Detection & Image Classifier.
   * - **Days 31–35**
     - LLM APIs & Prompting
     - Multi-provider APIs, streaming completions, few-shot prompting, and structured Pydantic outputs.
     - Cost-instrumented LLM caller tracking token economics.
   * - **Days 36–40**
     - Vector DBs & RAG
     - Dense embeddings, cosine similarity, FAISS/pgvector, HNSW indexing, chunking, and metadata.
     - Vector search index retrieving document passages.
   * - **Days 41–45**
     - Grounding & Fine-Tuning
     - Page citations, refusal fallbacks, hybrid search (BM25 + vector), reranking, and LoRA fine-tuning.
     - **Milestone 3:** Grounded PDF Research Assistant & Code Q&A.
   * - **Days 46–50**
     - Agent Architectures
     - Perception-reasoning-action loops, tool calling, JSON schema routing, and sandboxing.
     - Autonomous agent executing local tools in a loop.
   * - **Days 51–55**
     - ReAct & Agent Memory
     - ReAct pattern (Thought/Action/Observation), short-term buffers, and long-term vector memory.
     - ReAct agent with persistent session memory.
   * - **Days 56–60**
     - MCP & Multi-Agent
     - Model Context Protocol (MCP) clients/servers, multi-agent coordination, and human approval gates.
     - **Milestone 4:** Autonomous Data Agent & Coding Bot.
   * - **Days 61–65**
     - Automated Evals
     - Deterministic assertions, golden test datasets, and continuous regression testing in CI/CD.
     - Automated test runner reporting accuracy scores.
   * - **Days 66–70**
     - LLM-as-a-Judge & Safety
     - Evaluation rubrics, pairwise comparisons, hallucination testing, and NeMo output guardrails.
     - Automated hallucination detection verification pipeline.
   * - **Days 71–75**
     - Observability & APM
     - OpenTelemetry tracing, TTFT latency tracking, prompt caching, and cost attribution dashboards.
     - **Milestone 5:** AI Monitoring Dashboard & Eval Framework.
   * - **Days 76–80**
     - Docker & Serving
     - Multi-stage Dockerfiles, GPU container runtimes, and high-throughput model serving with vLLM/Ollama.
     - Containerized inference service running locally on GPU.
   * - **Days 81–85**
     - Cloud & Kubernetes
     - Cloud deployment (AWS/GCP/Render), Kubernetes Deployments, HPA scaling, and GitHub Actions CI/CD.
     - Live public cloud HTTPS endpoint serving requests.
   * - **Days 86–88**
     - AI System Design
     - End-to-end distributed system design, caching tiers, message queues, and prompt injection defense.
     - Architectural design document and capacity model.
   * - **Days 89–90**
     - Capstone Proof-of-Work
     - Consolidate public link, benchmark scorecard, unit economics profile, and reproducible repository.
     - **Milestone 6:** 4-Pillar Proof-of-Work Engineering Portfolio.

---

Related Topics
--------------

* :doc:`ai_paradigms` — Understand the spectrum from rule engines to machine learning, deep learning, and autonomous agents.
* :doc:`ai_engineering_concepts/index` — Deep dive into model fundamentals, conversation context, and output reliability.
* :doc:`prompt_engineering` — Systematic prompt frameworks (ART, CO-STAR) and context preparation.
* :doc:`practical_ai_workflows` — From prompt to product with verification gates.
* :doc:`vector_database/index` — Vector indexing algorithms, distance metrics, and storage trade-offs.
* :doc:`production_rag/index` — Production ingestion pipelines, hybrid retrieval, and monitoring.
* :doc:`production_rag/llm_gateway` — Centralized LLM gateway telemetry, exact and semantic caching, and token optimization.
* :doc:`agentic_rag` — Multi-step retrieval and reflection loops for complex reasoning.
* :doc:`agents` — Autonomous agent architectures, tool execution loops, and human-in-the-loop patterns.
* :doc:`agent_protocols/index` — Model Context Protocol (MCP) clients, servers, and security boundaries.
* :doc:`../backend/fastapi/index` — Production REST API engineering with FastAPI.
* :doc:`../devops/docker` — Containerization workflows and Dockerfile optimization.
* :doc:`../devops/machine_learning_for_devops` — GPU infrastructure, batch training, and distributed inference serving.
