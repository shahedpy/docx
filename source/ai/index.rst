Artificial Intelligence
=======================

Use these guides to learn core AI concepts, build model-powered features,
search your own data, and design reliable workflows. Start with the task you
need to do; you do not need to read every page in order.

.. figure:: assets/artificial-intelligence-topic-map.svg
   :alt: Applications send input to models and use the resulting output. Evaluation can guide
         changes to the data, prompts, retrieval, or model.
   :align: center
   :width: 100%
   :class: topic-infographic

   A simple view of an AI application: input, model, output, and evaluation.

Choose a guide
--------------

* **Follow the practical engineering roadmap:** Follow the :doc:`AI Engineer Roadmap
  <roadmap>` for a structured 90-day curriculum covering software engineering
  foundations, machine learning, LLM engineering, agentic AI, evaluation benchmarks,
  and cloud deployment.
* **Explore AI paradigms:** Read :doc:`AI Paradigms and Architecture Layers
  <ai_paradigms>` to understand the progression from rule-based systems to machine
  learning, deep learning, generative AI, and autonomous agents.
* **Understand model behavior:** Read :doc:`AI Engineering Concepts
  <ai_engineering_concepts/index>` for language models, context, sampling, and
  reliability.
* **Write better prompts:** Start with :doc:`Prompt Engineering
  <prompt_engineering>`; use :doc:`Practical AI Workflows
  <practical_ai_workflows>` to carry a task through review and delivery.
* **Search your own data:** Learn :doc:`Vector Databases <vector_database/index>`,
  then follow :doc:`Production RAG <production_rag/index>` for an end-to-end retrieval
  workflow, multi-source request lifecycle, and :doc:`LLM Gateway architecture
  <production_rag/llm_gateway>` for telemetry and token economics.
* **Build an agent:** Read :doc:`AI Agents <agents>` for agent loops, planning,
  memory, human-in-the-loop controls, and multi-agent patterns, and
  :doc:`Agent Protocols <agent_protocols/index>` for communication boundaries.
* **Run a model locally:** See :doc:`Ollama <ollama>` for local model setup and
  trade-offs.
* **Operate ML & LLM infrastructure:** See :doc:`Machine Learning and MLOps Fundamentals for DevOps
  <../devops/machine_learning_for_devops>` for batch GPU training, fault-tolerant checkpointing,
  VRAM sizing, and 24/7 autoscaled inference serving.
* **Find external tools and references:** Browse the :doc:`AI Resources
  directory <resources>`.

Suggested learning path
-----------------------

1. Start with :doc:`AI Paradigms and Architecture Layers <ai_paradigms>` to
   understand the continuum from rule engines to autonomous agents.
2. Follow the 90-day :doc:`AI Engineer Roadmap <roadmap>` for a hands-on
   implementation path from software foundations to production AI systems.
3. Learn the foundational mechanics in :doc:`AI Engineering Concepts
   <ai_engineering_concepts/index>` and practice writing clear requests with
   :doc:`Prompt Engineering <prompt_engineering>`.
4. Choose a small task and work through :doc:`Practical AI Workflows
   <practical_ai_workflows>`. Check the output before relying on it.
5. If the task needs your documents, learn :doc:`Vector Databases
   <vector_database/index>` and then :doc:`Production RAG <production_rag/index>`.
6. Add tools or automation only when needed. Use :doc:`AI Agents <agents>` and
   :doc:`Agent Protocols <agent_protocols/index>` to understand their responsibilities
   and boundaries.

The guides link to related topics, so you can follow only the parts that fit
your project.

.. toctree::
   :maxdepth: 2
   :caption: AI Topics

   ai_paradigms
   roadmap
   ai_engineering_concepts/index
   prompt_engineering
   practical_ai_workflows
   vector_database/index
   production_rag/index
   agentic_rag
   agent_protocols/index
   agents
   ollama
   resources
