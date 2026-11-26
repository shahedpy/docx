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

2. **Core AI Concepts and Model Mechanisms (Learn Next):**
   Master the 8 fundamental concepts that govern how models compute, remember, and act in
   :doc:`Core AI Concepts and Model Mechanisms <core_ai_concepts>`: self-attention,
   KV caching, temperature sampling, Mixture of Experts (MoE), weight quantization,
   LoRA, knowledge distillation, and the agent harness runtime. Use
   :doc:`AI Engineering Terms and Core Vocabulary <ai_engineering_terms>` as a
   quick-reference glossary across all layers.

3. **Core AI Engineering Concepts:**
   Master model mechanics in :doc:`AI Engineering Concepts <ai_engineering_concepts/index>`:
   tokens, embeddings, self-attention, :doc:`deep learning pipelines <ai_engineering_concepts/deep_learning_pipeline>`,
   :doc:`convolutional neural networks (CNNs) <ai_engineering_concepts/convolutional_neural_networks>`,
   :doc:`recurrent sequence models (RNN, LSTM, GRU) <ai_engineering_concepts/recurrent_and_sequence_models>`,
   :doc:`network resilience and Pydantic data contracts <ai_engineering_concepts/resilience_and_contracts>`,
   context window budgeting, and output reliability.

4. **Prompt Engineering and Structured Outputs:**
   Learn systematic instruction design in :doc:`Prompt Engineering <prompt_engineering>`:
   system prompts, few-shot conditioning, structured JSON schemas, and prompt frameworks.

5. **Practical AI Workflows:**
   Carry tasks from prompt to product in :doc:`Practical AI Workflows <practical_ai_workflows>`
   using iterative verification gates and automated test loops.

6. **Vector Databases and Similarity Search:**
   Learn external data indexing in :doc:`Vector Databases <vector_database/index>`:
   dense vector embeddings, similarity metrics, and indexing algorithms (HNSW, IVF).

7. **Production Retrieval-Augmented Generation (RAG):**
   Ground model output in :doc:`Production RAG <production_rag/index>`:
   :doc:`upstream data cleaning and layout-aware extraction <production_rag/data_cleaning>`,
   :doc:`text splitting and chunking strategies <production_rag/chunking_strategies>`,
   ingestion pipelines, :doc:`hybrid BM25, MMR, and synthesis chains <production_rag/retrieval_and_generation>`,
   :doc:`query transformations, ColBERT, GraphRAG, and multimodal RAG <production_rag/advanced_retrieval>`,
   centralized :doc:`LLM Gateway architecture <production_rag/llm_gateway>`,
   :doc:`RAGAS evaluation, scaling, and PII privacy <production_rag/operations>`, and
   :doc:`end-to-end system design scenarios <production_rag/system_design_scenarios>`.

8. **Cache-Augmented Generation (CAG) and RAG Comparison:**
   Learn when to bypass runtime search by preloading bounded, stable corpora
   into a reusable KV cache in
   :doc:`Cache-Augmented Generation (CAG) <cache_augmented_generation>`, and
   compare RAG vs. CAG latency, memory, freshness, and hybrid trade-offs.

9. **Autonomous AI Agents:**
   Build systems that reason and execute actions in :doc:`AI Agents <agents>`:
   perception-reasoning-action loops, the ReAct pattern, short-term and episodic memory,
   and human-in-the-loop safety controls.

10. **Agent Orchestration and Multi-Agent Workflows:**
    Coordinate teams of specialized agents in :doc:`Agent Orchestration <agent_orchestration>`:
    hub vs. mesh topologies, six work-routing patterns (sequential, parallel, router,
    supervisor–worker, hierarchical, peer-to-peer), silent error mitigation, durable state,
    spend caps, and incremental adoption.

11. **Agent Protocols and Tool Connectivity:**
    Standardize agent boundaries in :doc:`Agent Protocols <agent_protocols/index>`:
    function calling, Model Context Protocol (MCP) clients and servers, Agent2Agent (A2A),
    and permission sandboxes.

12. **Agentic, Adaptive, and Self-Correcting RAG:**
    Combine multi-step agent reasoning, Adaptive routing, Corrective RAG (CRAG),
    Self-RAG reflection, and multi-hop retrieval in :doc:`Agentic RAG <agentic_rag>`.

13. **AI Evaluation and Observability:**
    Measure and safeguard quality in :doc:`AI Evaluation and Observability <evaluation_and_observability>`:
    automated evaluation suites, LLM-as-a-judge rubrics, hallucination detection,
    and OpenTelemetry distributed tracing for latency (TTFT) and token spend.

14. **Data Versioning and Reproducible AI Pipelines:**
    Couple code, datasets, parameters, evaluation sets, and model artifacts with
    :doc:`Data Versioning for AI Systems <data_versioning>`: DVC pointer architecture,
    ``dvc.yaml`` DAGs, ``dvc.lock`` lineage, ephemeral ``dvc exp`` sweeps, RAG corpus
    versioning, and daily team workflows.

15. **Production Architecture and Deployment:**
    Deliver scalable systems in :doc:`Production AI Architecture and Deployment <production_deployment>`:
    decoupled FastAPI REST APIs, multi-stage Docker containerization, GPU model serving (vLLM, Ollama),
    system design capacity planning, and engineering proof-of-work standards.

16. **Local Model Runtimes and Serving:**
    Run and serve models on private hardware with :doc:`Ollama <ollama>`.

17. **Tools and References:**
    Explore curated libraries, frameworks, and benchmarks in :doc:`AI Resources <resources>`.

18. **Foundations and Systems Architecture:**
    Master language model mechanics and enterprise system design in
    :doc:`Generative AI and LLM Foundations Guide <llm_foundations>`,
    covering the :ref:`13 Core LLM Foundations Topics <llm-foundations-13-questions>`
    (from token mechanics to MCP and agents) alongside senior architectural pillars and production triage.

.. toctree::
   :maxdepth: 2
   :caption: AI Learning Path

   ai_paradigms
   core_ai_concepts
   ai_engineering_terms
   ai_engineering_concepts/index
   prompt_engineering
   practical_ai_workflows
   vector_database/index
   production_rag/index
   cache_augmented_generation
   agents
   agent_orchestration
   agent_protocols/index
   agentic_rag
   evaluation_and_observability
   data_versioning
   production_deployment
   ollama
   llm_foundations
   resources
