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

Progressive Learning Path
-------------------------

Follow this structured sequence to build hands-on mastery:

1. **AI Paradigms and Architecture Continuum:**
   Start with :doc:`AI Paradigms and Architecture Layers <ai_paradigms>` to
   understand the continuum from deterministic rule engines to classical machine
   learning, deep learning, foundation models, and autonomous agents. The page
   also covers AI history, capability scope, and representative applications.

2. **Classical Machine Learning Foundations:**
   Before studying model internals, work through the canonical guides in
   :doc:`Machine Learning <../data_analytics/machine_learning/index>`:
   :doc:`fundamentals <../data_analytics/machine_learning/fundamentals>` for
   learning paradigms and the training loop,
   :doc:`data and model training <../data_analytics/machine_learning/data_and_model_training>`
   for datasets, preprocessing, leakage-safe pipelines, and the project lifecycle,
   :doc:`supervised learning <../data_analytics/machine_learning/supervised_learning>`
   and :doc:`unsupervised learning <../data_analytics/machine_learning/unsupervised_learning>`
   for algorithms and use cases, and
   :doc:`model development <../data_analytics/machine_learning/model_development>`
   plus :doc:`model evaluation <../data_analytics/model_evaluation>` for validation,
   metrics, and error analysis. These pages include the relevant workflow,
   algorithm, and evaluation infographics.

3. **Deep Learning and Model Foundations:**
   Master model mechanics in :doc:`AI Engineering Concepts <ai_engineering_concepts/index>`:
   tokens, embeddings, self-attention, :doc:`deep learning pipelines <ai_engineering_concepts/deep_learning_pipeline>`,
   :doc:`convolutional neural networks (CNNs) <ai_engineering_concepts/convolutional_neural_networks>`,
   :doc:`recurrent sequence models (RNN, LSTM, GRU) <ai_engineering_concepts/recurrent_and_sequence_models>`,
   :doc:`network resilience and Pydantic data contracts <ai_engineering_concepts/resilience_and_contracts>`,
   context window budgeting, and output reliability.

4. **Core AI Concepts and Model Mechanisms:**
   Study how models compute, remember, and act in
   :doc:`Core AI Concepts and Model Mechanisms <core_ai_concepts>`: self-attention,
   KV caching, temperature sampling, Mixture of Experts (MoE), weight quantization,
   LoRA, knowledge distillation, and the agent harness runtime. Use
   :doc:`AI Engineering Terms and Core Vocabulary <ai_engineering_terms>` as a
   quick-reference glossary across these topics.

5. **Generative AI and Language Model Foundations:**
   Learn token mechanics, context windows, embeddings, transformer inference,
   grounding, and production system architecture in
   :doc:`Generative AI and LLM Foundations <llm_foundations>`. Follow one prompt
   through the stack in the :ref:`worked prompt walkthrough <llm-prompt-walkthrough>`.

6. **Prompt Engineering and Structured Outputs:**
   Learn systematic instruction design in :doc:`Prompt Engineering <prompt_engineering>`:
   system prompts, few-shot conditioning, structured JSON schemas, and prompt frameworks.

7. **Practical AI Workflows:**
   Carry tasks from prompt to product in :doc:`Practical AI Workflows <practical_ai_workflows>`
   and see :ref:`ai-api-integration` for model requests and output validation.
   For the separate publisher use case of discoverability in generated answers,
   see :doc:`AI Search Visibility: GEO and AEO <ai_search_visibility>`.

8. **Vector Databases and Similarity Search:**
   Learn external data indexing in :doc:`Vector Databases <vector_database/index>`:
   dense vector embeddings, similarity metrics, and indexing algorithms (HNSW, IVF).

9. **Production Retrieval-Augmented Generation (RAG):**
   Ground model output in :doc:`Production RAG <production_rag/index>`:
   :doc:`upstream data cleaning and layout-aware extraction <production_rag/data_cleaning>`,
   :doc:`text splitting and chunking strategies <production_rag/chunking_strategies>`,
   ingestion pipelines, :doc:`hybrid BM25, MMR, and synthesis chains <production_rag/retrieval_and_generation>`,
   :doc:`query transformations, ColBERT, GraphRAG, and multimodal RAG <production_rag/advanced_retrieval>`,
   centralized :doc:`LLM Gateway architecture <production_rag/llm_gateway>`,
   :doc:`RAGAS evaluation, scaling, and PII privacy <production_rag/operations>`, and
   :doc:`end-to-end system design scenarios <production_rag/system_design_scenarios>`.
   Apply layered controls for retrieval access, prompt injection, output
   validation, and tool actions in
   :doc:`Guardrails for RAG and Agents <ai_engineering_concepts/prompt_injection_security>`.

10. **Cache-Augmented Generation (CAG) and RAG Comparison:**
    Learn when to bypass runtime search by preloading bounded, stable corpora
    into a reusable KV cache in
    :doc:`Cache-Augmented Generation (CAG) <cache_augmented_generation>`, and
    compare RAG vs. CAG latency, memory, freshness, and hybrid trade-offs.

11. **AI Evaluation and Observability:**
    Measure and safeguard quality in :doc:`AI Evaluation and Observability <evaluation_and_observability>`:
    automated evaluation suites, LLM-as-a-judge rubrics, hallucination detection,
    and OpenTelemetry distributed tracing for latency (TTFT) and token spend.

12. **Autonomous AI Agents:**
    Build systems that reason and execute actions in :doc:`AI Agents <agents>`:
    perception-reasoning-action loops, the ReAct pattern, short-term and episodic memory,
    and human-in-the-loop safety controls. Apply scoped tool permissions,
    bounded execution, and output checks from
    :doc:`Guardrails for RAG and Agents <ai_engineering_concepts/prompt_injection_security>`.
    For coding-agent product architecture across completion, repository
    context, execution, and review, see :doc:`AI Coding Agent System Design
    <coding_agent_system_design>`. For repository-specific boundaries, code
    review, and CI security, see :doc:`Coding Agent Workflows and Repository
    Safety <coding_agent_workflows>`.

13. **Agent Orchestration and Multi-Agent Workflows:**
    Coordinate teams of specialized agents in :doc:`Agent Orchestration <agent_orchestration>`:
    hub vs. mesh topologies, six work-routing patterns (sequential, parallel, router,
    supervisor–worker, hierarchical, peer-to-peer), silent error mitigation, durable state,
    spend caps, and incremental adoption.

14. **Stateful Agent Workflows:**
    Build explicit nodes, state, conditional routes, loops, checkpoints, and
    review gates in the :doc:`LangGraph Guide <langgraph/index>`. Use it when
    workflow control and resumability are part of the application design.

15. **Framework Selection for RAG and Agents:**
    Compare RAG and agent framework roles in
    :doc:`Selecting Frameworks for RAG and Agent Workflows <framework_selection>`:
    retrieval and data composition, prompt-program optimization, workflow control,
    current Microsoft project lineage, and a workload-driven selection path.

16. **Agent Protocols and Tool Connectivity:**
    Standardize agent boundaries in :doc:`Agent Protocols <agent_protocols/index>`:
    function calling, Model Context Protocol (MCP) clients and servers, Agent2Agent (A2A),
    and permission sandboxes.

17. **Agentic, Adaptive, and Self-Correcting RAG:**
    Combine multi-step agent reasoning, Adaptive routing, Corrective RAG (CRAG),
    Self-RAG reflection, and multi-hop retrieval in :doc:`Agentic RAG <agentic_rag>`.

18. **Data Versioning and Reproducible AI Pipelines:**
    Couple code, datasets, parameters, evaluation sets, and model artifacts with
    :doc:`Data Versioning for AI Systems <data_versioning>`: DVC pointer architecture,
    ``dvc.yaml`` DAGs, ``dvc.lock`` lineage, ephemeral ``dvc exp`` sweeps, RAG corpus
    versioning, and daily team workflows.

19. **Production Architecture and Deployment:**
    Deliver scalable systems in :doc:`Production AI Architecture and Deployment <production_deployment>`:
    decoupled FastAPI REST APIs, multi-stage Docker containerization, GPU model serving (vLLM, Ollama),
    system design capacity planning, and engineering proof-of-work standards.
    For managed model inference on AWS, follow :doc:`Amazon Bedrock <amazon_bedrock>`.

20. **Local Model Runtimes and Serving:**
    Run and serve models on private hardware with :doc:`Ollama <ollama>`.

21. **Tools and References:**
    Explore curated libraries, frameworks, and benchmarks in :doc:`AI Resources <resources>`.

AI Engineering Practice Project
-------------------------------

Build a support-ticket router that proposes a queue and sends uncertain cases
to a human reviewer. An AI engineer defines the routing objective with the
support team, builds and evaluates the model, ships it behind an API, and
monitors whether it continues to help in production. Use synthetic or
de-identified tickets with a short description and a reviewed queue label.

1. **Python and programming.** Use :doc:`Python <../programming/python>` to
   parse ticket records, validate required fields, and implement a keyword
   baseline. Use :doc:`Git <../git/index>` to track code and fixtures. Test
   empty descriptions, unknown queues, and malformed records before training.
2. **Machine learning.** After studying
   :doc:`data and model training <../data_analytics/machine_learning/data_and_model_training>`,
   train a text classifier with TF-IDF features. Split by ticket thread to keep
   related messages together. Use separate validation data to tune thresholds
   for human review, and report macro F1 and per-queue recall on held-out data.
   The :doc:`machine learning guides <../data_analytics/machine_learning/index>`
   also cover regression for numeric targets and clustering for exploring
   unlabeled tickets.
3. **Deep learning.** Use the :doc:`PyTorch training pipeline <ai_engineering_concepts/deep_learning_pipeline>`
   to build a neural comparator, such as an embedding layer with a small
   classification head. Compare it with the keyword and TF-IDF baselines on
   the same held-out tickets. Review :doc:`CNNs <ai_engineering_concepts/convolutional_neural_networks>`
   for local patterns and :doc:`RNNs and gated sequence models <ai_engineering_concepts/recurrent_and_sequence_models>`
   for recurrent processing.

.. figure:: assets/ai-ticket-model-comparison.svg
   :alt: Keyword rules, a TF-IDF classifier, and a neural classifier share the same held-out tickets and evaluation criteria.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare routing approaches on identical held-out tickets with a common evaluation protocol.

4. **LLMs and generative AI.** Use :doc:`LLM foundations <llm_foundations>`
   and :doc:`prompt engineering <prompt_engineering>` to prototype a
   structured routing suggestion. Use embeddings and :doc:`RAG <production_rag/index>`
   to retrieve current queue policies and cite the policy behind a suggestion.
   Evaluate :doc:`fine-tuning techniques <core_ai_concepts>` when repeated
   behavior errors persist, and use an :doc:`agent <agents>` if the workflow
   genuinely needs multiple tool calls. Keep queue reassignment subject to
   human approval.
5. **APIs and deployment.** Follow
   :doc:`production deployment <production_deployment>` to expose a FastAPI
   endpoint that returns the proposed queue, the model version, and a review
   flag. Package it with Docker, deploy the container to a staging host or
   cloud platform, and verify invalid requests, model readiness, and inference
   latency.
6. **MLOps.** Apply :doc:`MLOps fundamentals <../devops/machine_learning_for_devops>`
   to version the data, model, and serving image. Run evaluation and API
   contract checks in CI/CD. Release gradually and monitor latency, review rate,
   and misroutes confirmed by reviewers. Compare release signals with agreed
   limits and keep the previous model and serving image available for rollback.

.. figure:: assets/ai-ticket-release-decision.svg
   :alt: Route a small share of traffic to a new version, compare operational and routing metrics with agreed limits, then expand or roll back.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use production signals and reviewer feedback to decide whether to expand a release.

.. toctree::
   :maxdepth: 2
   :caption: AI Learning Path

   ai_paradigms
   ai_engineering_concepts/index
   ai_engineering_terms
   core_ai_concepts
   llm_foundations
   prompt_engineering
   practical_ai_workflows
   ai_search_visibility
   vector_database/index
   production_rag/index
   cache_augmented_generation
   evaluation_and_observability
   agents
   coding_agent_system_design
   coding_agent_workflows
   agent_orchestration
   langgraph/index
   framework_selection
   agent_protocols/index
   agentic_rag
   data_versioning
   production_deployment
   amazon_bedrock
   ollama
   resources
