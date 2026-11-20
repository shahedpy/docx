Artificial Intelligence
=======================

Use these guides to learn core AI concepts, build model-powered features,
search your own data, design autonomous agents, evaluate accuracy, and deploy
reliable production systems.

.. figure:: assets/ai-engineer-roadmap-topic-map.svg
   :alt: A structured 6-phase engineering curriculum architecture progressing from software engineering fundamentals to machine learning, LLM engineering, autonomous agents, evaluation benchmarks, and cloud system deployment.
   :align: center
   :width: 100%
   :class: topic-infographic

   A progressive engineering curriculum architecture from software foundations to production AI systems.

Suggested Learning Progression: Which to Learn First, Which to Learn Next
--------------------------------------------------------------------------------

Follow this structured sequence to build hands-on mastery:

1. **Paradigms and Architecture Continuum (Learn First):**
   Start with :doc:`AI Paradigms and Architecture Layers <ai_paradigms>` to
   understand the continuum from deterministic rule engines to classical machine
   learning, deep learning, foundation models, and autonomous agents.

2. **Core AI Engineering Concepts:**
   Master model mechanics in :doc:`AI Engineering Concepts <ai_engineering_concepts/index>`:
   tokens, embeddings, self-attention, :doc:`deep learning pipelines <ai_engineering_concepts/deep_learning_pipeline>`,
   :doc:`network resilience and Pydantic data contracts <ai_engineering_concepts/resilience_and_contracts>`,
   context window budgeting, and output reliability.

3. **Prompt Engineering and Structured Outputs:**
   Learn systematic instruction design in :doc:`Prompt Engineering <prompt_engineering>`:
   system prompts, few-shot conditioning, structured JSON schemas, and prompt frameworks.

4. **Practical AI Workflows:**
   Carry tasks from prompt to product in :doc:`Practical AI Workflows <practical_ai_workflows>`
   using iterative verification gates and automated test loops.

5. **Vector Databases and Similarity Search:**
   Learn external data indexing in :doc:`Vector Databases <vector_database/index>`:
   dense vector embeddings, similarity metrics, and indexing algorithms (HNSW, IVF).

6. **Production Retrieval-Augmented Generation (RAG):**
   Ground model output in :doc:`Production RAG <production_rag/index>`:
   :doc:`upstream data cleaning and layout-aware extraction <production_rag/data_cleaning>`,
   :doc:`text splitting and chunking strategies <production_rag/chunking_strategies>`,
   ingestion pipelines, page-level citations, strict refusal fallbacks,
   and centralized :doc:`LLM Gateway architecture <production_rag/llm_gateway>` for caching
   and token unit economics.

7. **Autonomous AI Agents:**
   Build systems that reason and execute actions in :doc:`AI Agents <agents>`:
   perception-reasoning-action loops, the ReAct pattern, short-term and episodic memory,
   and human-in-the-loop safety controls.

8. **Agent Protocols and Tool Connectivity:**
   Standardize agent boundaries in :doc:`Agent Protocols <agent_protocols/index>`:
   function calling, Model Context Protocol (MCP) clients and servers, and permission sandboxes.

9. **Agentic RAG:**
   Combine multi-step agent reasoning with dynamic multi-source retrieval in :doc:`Agentic RAG <agentic_rag>`.

10. **AI Evaluation and Observability:**
    Measure and safeguard quality in :doc:`AI Evaluation and Observability <evaluation_and_observability>`:
    automated evaluation suites, LLM-as-a-judge rubrics, hallucination detection,
    and OpenTelemetry distributed tracing for latency (TTFT) and token spend.

11. **Production Architecture and Deployment:**
    Deliver scalable systems in :doc:`Production AI Architecture and Deployment <production_deployment>`:
    decoupled FastAPI REST APIs, multi-stage Docker containerization, GPU model serving (vLLM, Ollama),
    system design capacity planning, and engineering proof-of-work standards.

12. **Local Model Runtimes and Serving:**
    Run and serve models on private hardware with :doc:`Ollama <ollama>`.

13. **Tools and References:**
    Explore curated libraries, frameworks, and benchmarks in :doc:`AI Resources <resources>`.

14. **Interview Preparation and System Design:**
    Prepare for technical interviews and system design challenges in
    :doc:`Generative AI and LLM Foundations Interview Guide <interview_questions>`,
    covering the :ref:`13 Core LLM Foundations Questions <llm-foundations-13-questions>`
    (from token mechanics to MCP and agents) alongside senior architectural pillars and production triage.

.. toctree::
   :maxdepth: 2
   :caption: AI Learning Path

   ai_paradigms
   ai_engineering_concepts/index
   prompt_engineering
   practical_ai_workflows
   vector_database/index
   production_rag/index
   agents
   agent_protocols/index
   agentic_rag
   evaluation_and_observability
   production_deployment
   ollama
   interview_questions
   resources
