Artificial Intelligence
=======================

.. figure:: assets/artificial-intelligence-topic-map.svg
   :alt: Examples and labels inform training or model selection. A model receives application input
         to produce a prediction or generated output. Evaluation feeds changes to data, prompts,
         retrieval, or the model.
   :align: center
   :width: 100%
   :class: topic-infographic

   Separate model development from application inference.

This section collects practical notes on modern AI workflows, model usage, and
deployment-adjacent concepts.

For everyday AI work, follow :doc:`Practical Prompt Engineering
<prompt_engineering>`, then :doc:`Practical AI Workflows: From Prompt to
Product <practical_ai_workflows>`. The latter covers choosing tools,
connecting tasks, creating content, and validating a first product. Its
:ref:`PROMPTS overview <ai-prompts-framework>` expands all seven letters,
including Trigger and Synthesize for automation and complete systems.

Python-to-AI Backend Roadmap
----------------------------

Follow this path to build and deploy a Python API that uses a language model.
Each stage links to the existing guide for the full explanation; the optional
framework links point to their maintained official documentation.

1. **Strengthen Python fundamentals.** Review variables, collections,
   conditions, loops, functions, files, and exceptions in
   :doc:`Python <../programming/python>` and
   :doc:`Programming Fundamentals <../programming/fundamentals>`.
2. **Practice problem solving.** Work through data structures, search,
   complexity, and reusable patterns in :doc:`Data Structures and Algorithms
   <../dsa/index>`. Explain your approach and test edge cases before optimizing.
3. **Build a backend API.** Learn HTTP, request validation, JSON responses,
   authentication, and error handling in :doc:`Backend Development
   <../backend/index>`, :doc:`API Fundamentals <../backend/api>`, and
   :doc:`Authentication <../authentication/index>`. Choose one framework for
   your first project: the local guides cover :doc:`FastAPI
   <../backend/fastapi/index>` and :doc:`Django <../backend/django/index>`, and
   the :doc:`framework overview <../backend/overview>` compares Flask;
   the `official Flask tutorial <https://flask.palletsprojects.com/en/stable/tutorial/>`__
   is another route.
4. **Persist application data.** Learn SQL and relational modeling with
   :doc:`SQL <../sql/index>` and :doc:`PostgreSQL <../postgres/index>`. Add an
   ORM only after you understand the queries it generates; the
   :doc:`backend shipping checklist <../backend/shipping_checklist>` compares
   database and ORM choices, and the `SQLAlchemy Unified Tutorial
   <https://docs.sqlalchemy.org/en/20/tutorial/index.html>`__ covers its Core
   and ORM APIs. Treat MongoDB as an optional choice for document-shaped data,
   using its `data model documentation <https://www.mongodb.com/docs/manual/data-modeling/>`__
   to understand its trade-offs.
5. **Version and deploy the service.** Use :doc:`Git <../git/index>` and
   :doc:`GitHub Collaboration <../git/github>`, learn
   basic :doc:`Linux administration <../devops/linux/index>`, keep
   configuration outside source code, and package the app with
   :doc:`Docker <../devops/docker>`. Follow the backend
   :doc:`shipping checklist <../backend/shipping_checklist>` and
   :doc:`security guidance <../devops/security>`; pick one hosting target and
   verify health checks, logs, and recovery before calling the release done.
6. **Add model capabilities.** Learn model input and output, tokens,
   self-attention, temperature and sampling settings, fine-tuning, model
   distillation, quantization, stateless architectures, prompt injection defenses,
   mechanistic interpretability and activation steering, world models and interactive simulation, context
   limits, prompting, and evaluation in :doc:`AI Engineering Concepts
   <ai_engineering_concepts>`. Use :doc:`Ollama <ollama>` to experiment with a
   local model, or connect a hosted model through its provider API.
7. **Add retrieval and finish a project.** Study embeddings, chunking,
   metadata, mathematical pipeline mechanics, and retrieval in :doc:`Vector Database <vector_database>` and the
   RAG section of :doc:`AI Engineering Concepts <ai_engineering_concepts>`.
   Then follow :doc:`Production Retrieval-Augmented Generation
   <production_rag>` for ingestion, context assembly, evaluation, and
   monitoring. Build a document assistant that returns source references,
   handles unanswerable questions, and has tests for retrieval and API
   behavior. The :doc:`AI chatbot project idea <../ideas/full_stack_projects>`
   is a starting point. A framework such as `LangChain's Python learning guides
   <https://docs.langchain.com/oss/python/learn>`__ is optional; first make
   sure you can trace the model call and retrieval steps your application runs.

Core Topics
-----------

The engineering guide covers language models, the self-attention mechanism,
sampling parameters (temperature, Top-P, Top-K), fine-tuning, model
distillation, model quantization, stateless architectures, multi-turn conversation state,
prompt injection and security boundaries, mechanistic interpretability, Sparse Autoencoders,
activation steering, world models and interactive simulation, retrieval, prompting, model
evaluation, and agent concepts. The prompting guide turns task requirements into
reusable instructions; the practical workflows guide connects those
instructions to reviewed artifacts and products. The production RAG guide
develops the ingestion-to-monitoring workflow, and the vector database guide
expands semantic search, neural encoding, and mathematical retrieval mechanics. The Agentic RAG guide compares traditional pipeline
retrieval with autonomous multi-agent federation across MCP servers, web search,
and cloud engines. The agent protocols guide details four communication
boundaries (AG-UI, Function Calling, MCP, and Agent2Agent), including the 5-layer
Model Context Protocol stack, 6-stage runtime message flows, transport options,
an architectural comparison between MCP and Function Calling, and security governance.
The agents guide explores autonomous agent loops (perceive, decide, act, observe),
autonomy levels, reusable skills, tool use patterns, and human-in-the-loop controls.
Ollama provides a local model workflow. The resources directory keeps external references
separate from reusable engineering guidance.

.. toctree::
    :maxdepth: 2
    :caption: AI Topics
    
    ai_engineering_concepts
    prompt_engineering
    practical_ai_workflows
    vector_database
    production_rag
    agentic_rag
    agent_protocols
    agents
    ollama
    resources
