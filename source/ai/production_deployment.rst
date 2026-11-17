.. _ai-production-deployment:

Production AI Architecture and Deployment
=========================================

A service running locally on ``localhost:8000`` is a prototype, not production software.
Operating generative AI and machine learning systems in production requires decoupled
architectures, strict data contracts, containerized runtimes, high-throughput model
serving engines, and resilient cloud deployment.

.. figure:: assets/ai-production-deployment-stack.svg
   :alt: Architectural diagram illustrating a decoupled frontend and FastAPI backend hosted on cloud PaaS with public HTTPS access, health checks, and the four proof-of-work engineering deliverables.
   :align: center
   :width: 100%
   :class: topic-infographic

   Decoupling the API backend from the UI client allows independent scaling, containerization, and public cloud deployment.

Overview
--------

Production AI architectures separate stateless API orchestration from stateful storage,
vector indexing, and model inference runtimes. This decoupling ensures:

* **Independent Scaling:** Scale the lightweight HTTP routing layer independently from compute-heavy GPU inference clusters.
* **Fault Isolation:** Prevent UI crashes from disrupting backend asynchronous queues or scheduled ingestion pipelines.
* **Security Boundaries:** Keep private API keys, database credentials, and internal indices securely vaulted within the private network.

Decoupled FastAPI Service Architecture
--------------------------------------

Separate systems into an asynchronous backend REST API (powered by FastAPI and Uvicorn)
and an independent frontend client (such as React, Vue, or Streamlit):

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

Multi-Stage Docker Containerization
-----------------------------------

Containerize AI applications using multi-stage builds to minimize image footprint,
accelerate CI/CD layer caching, and eliminate build-time tools from the production runtime:

.. code-block:: dockerfile

   # Build stage: compile dependencies and install wheels
   FROM python:3.11-slim AS builder
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir --user -r requirements.txt

   # Runtime stage: copy only runtime dependencies
   FROM python:3.11-slim
   WORKDIR /app
   COPY --from=builder /root/.local /root/.local
   COPY . .
   ENV PATH=/root/.local/bin:$PATH
   EXPOSE 8000
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

Model Serving & Infrastructure
------------------------------

For self-hosted foundation models and fine-tuned checkpoints:

* **High-Throughput Runtimes:** Use specialized serving runtimes such as **vLLM**,
  **TensorRT-LLM**, or **Ollama** that implement PagedAttention and continuous batching.
* **GPU Memory Budgeting:** Calculate model memory footprint (:math:`M = \text{Parameters} \times \text{Bytes per Parameter}`)
  plus KV cache overhead and activation memory.
* **Auto-Scaling:** Configure Horizontal Pod Autoscalers (HPA) in Kubernetes triggered
  by GPU duty cycle and queue depth rather than CPU utilization alone.

AI System Design & Trade-offs
-----------------------------

When designing end-to-end AI applications:

* **Rate Limits and Spike Handling:** Enforce token-bucket client rate limiters and
  asynchronous Celery/Redis queues to prevent thread exhaustion during traffic spikes.
* **Caching Tiers:** Deploy exact SHA-256 hash caching for identical requests and
  semantic vector caching for high-volume repeat queries.
* **Vector Index Scaling:** Transition from in-memory flat indices (FAISS) to distributed
  vector databases (pgvector with HNSW indexing, Qdrant) as document volume grows.

The Four Pillars of Engineering Proof-of-Work
---------------------------------------------

A production-ready AI engineering project is defined by four tangible deliverables:

1. **A Live, Publicly Accessible Link:** A deployed application endpoint with public HTTPS
   (backed by cloud PaaS or container orchestration) that can be tested with real queries.
2. **An Empirical Benchmark Scorecard:** Documented regression test results demonstrating
   quantitative accuracy, citation precision, and grounded refusal behavior.
3. **Calculated Unit Economics Profile:** A clear breakdown of token consumption, cost per
   query, and latency metrics under load.
4. **A Production-Ready Codebase:** A clean version-controlled repository containing architecture
   diagrams, a sanitized ``.env.example``, automated test suites, and reproducible Docker configurations.

Related Topics
--------------

* :doc:`production_rag/llm_gateway` — LLM gateway caching, model routing, and token economics.
* :doc:`evaluation_and_observability` — Automated evaluation benchmarks and OpenTelemetry tracing.
* :doc:`ollama` — Local model serving with Ollama.
* :doc:`../backend/fastapi/index` — Comprehensive FastAPI backend engineering.
* :doc:`../devops/docker` — Containerization workflows and Dockerfile best practices.
* :doc:`../devops/machine_learning_for_devops` — GPU infrastructure and distributed inference serving.
