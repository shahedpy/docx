.. _forward-deployed-engineering-roadmap:

Forward Deployed Engineering Roadmap
====================================

.. figure:: assets/forward-deployed-engineering-roadmap.svg
   :alt: Six connected learning stages move from software and system design through customer discovery, integration, AI workflows, evaluation and security, then production operations and measurable improvement.
   :align: center
   :width: 100%
   :class: topic-infographic

   Learn the engineering foundations, then connect them to customer workflows
   and production outcomes.

Overview
--------

A **forward deployed engineer (FDE)** works at the boundary between a product
team and a customer's real workflows, data, and systems. This roadmap treats
the role as a combination of software engineering, solution integration, AI
engineering, deployment, and field discovery. Job titles and team boundaries
vary; use the roadmap as a learning map rather than a universal job
specification.

The aim is to deliver a bounded, secure, measurable solution that people can
operate and improve. Start with the customer delivery workflow, use the pilot
to see how the pieces fit, and follow the topic inventory to study each
discipline in depth.

How to use this roadmap
-----------------------

1. Follow the stages in order when learning. Earlier stages provide the
   software, systems, data, and deployment foundations used later.
2. In a customer engagement, begin with the customer's workflow, constraints,
   baseline, and success measures. Choose only the technical topics needed to
   solve that problem.
3. Use the linked guides for concepts already covered in depth. Treat the
   remaining inventory as a study and project-planning map, not as a claim that
   every concept needs a separate implementation.
4. Build a small, verifiable artifact at each stage. Keep evidence such as
   tests, evaluation results, deployment notes, operational metrics, and user
   feedback with the artifact.

Customer delivery and product feedback
---------------------------------------

The learning sequence is not the delivery sequence. In an engagement, an FDE
first learns how the work happens, then builds with the customer inside the
constraints of existing systems. Production evidence and user feedback should
inform shared product and research work.

.. figure:: assets/forward-deployed-engineering-field-loop.svg
   :alt: Customer workflows and existing systems inform an FDE partnership that maps the work, integrates data and APIs, and co-builds a solution. The deployed system's usage, evaluation failures, and support signals flow back to product and research for reusable improvements.
   :align: center
   :width: 100%
   :class: topic-infographic

   Field work connects customer context to a production system and carries
   operational evidence back into product development.

.. _fde-delivery-workflow:

Customer delivery workflow
--------------------------

.. figure:: assets/fde-delivery-workflow.svg
   :alt: Discover produces a scoped brief and baseline, Build a tested vertical
         slice, Integrate a verified connection and migration plan, and Operate
         an owned production service. Production evidence feeds the next discovery cycle.
   :align: center
   :width: 100%
   :class: topic-infographic

   Each phase leaves evidence that the customer and engineering team can review
   together.

1. **Discover.** Observe operators completing a real task, then map its
   stakeholders, steps, data owners, and system dependencies. Agree on a
   baseline, pilot scope, success measures, and explicit acceptance criteria.
2. **Build.** Prototype the riskiest assumption, then implement one vertical
   slice through the API, business rules, and data path. Start with a
   deterministic baseline and add a model where evaluation shows a gain. Test
   expected behavior and the failures that would interrupt the workflow.
3. **Integrate.** Connect the customer identity provider, enterprise APIs, and
   data pipelines in a test environment. Agree on field mappings, access
   scopes, cutover steps, and reconciliation. Bring the migration owner into
   the rehearsal.
4. **Operate.** Roll out to a limited cohort, observe service and workflow
   metrics, and review failures with users. Hand over a runbook, access
   ownership, and escalation contacts. Use adoption and incident evidence to
   scope the next change.

.. _fde-pilot-to-handover:

A pilot from discovery to handover
----------------------------------

A customer wants its support team to route incoming tickets faster. The pilot
covers one team and a small set of queues. Sample recent tickets with the
support lead, identify where work waits, and record the median time from
ticket creation to arrival in the first correct queue. Track the proportion
of reviewed suggestions that operators correct, and agree on the improvement
and review criteria before rollout.

.. figure:: assets/fde-ticket-routing-pilot.svg
   :alt: A scoped connector reads tickets into the Python API. The API reads
         approved policies from a retrieval index and sends a cited suggestion
         to a reviewer, who confirms or corrects it in the ticketing system.
         Without sufficient policy evidence, the API defers to manual routing.
   :align: center
   :width: 100%
   :class: topic-infographic

   The ticketing system owns queue assignments. The pilot gathers evidence and
   proposes a queue for an operator to review.

* **Build and integrate.** Use approved sample tickets, a read-only connector,
  and a Python API. Add :doc:`retrieval-augmented generation (RAG)
  <../ai/production_rag/index>` for policy-backed suggestions. Apply the
  operator's tenant and queue permissions before retrieving approved routing
  policies. Return a suggested queue, explanation, and source citation. When
  the evidence is missing or ambiguous, leave the ticket for manual routing.
* **Verify and ship.** Test invalid tickets, stale policies, connector
  timeouts, and requests outside the caller's scope. Deploy a versioned
  container and run in shadow mode first. Compare its suggestions with actual
  routing decisions by queue. Measure workflow time once a limited cohort can
  see and review suggestions. Check the correction rate and cases where the
  service deferred before expanding the rollout.
* **Operate and hand over.** Track latency, connector errors, policy index
  freshness, and user feedback. If the pilot breaches its agreed limits,
  disable suggestions and fall back to manual routing. Record the connector
  owner, credential rotation, incident contacts, and how to rerun the
  evaluation. Keep queue mappings in customer configuration and share
  reusable components and operating lessons with the product team.

Topic inventory
---------------

Stage 1: Build engineering foundations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Software Engineering
^^^^^^^^^^^^^^^^^^^^

* Async and concurrency
* Data structures and algorithms (DSA)
* REST and gRPC APIs
* Spec-driven development
* Pydantic, type systems, and runtime input validation
* Production Python modules, configuration, and logging
* SQL query optimization
* Testing and mocking
* AI coding agents

Read :ref:`Production Python <production-python>`,
:doc:`Programming Fundamentals <../programming/index>`,
:doc:`Data Structures and Algorithms <../dsa/index>`,
:doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`,
:doc:`Microservices and gRPC <../system_analysis_and_design/microservices>`,
:ref:`FastAPI service boundaries <fastapi-service-boundaries>`,
:ref:`Flask <api-flask>`,
:doc:`SQL <../sql/index>`, :doc:`Software Testing
<../software_testing/index>`, and :doc:`Practical AI Workflows
<../ai/practical_ai_workflows>`.

System Design
^^^^^^^^^^^^^

* Distributed systems
* Idempotency
* Caching strategies
* Gateway patterns
* Non-functional requirements
* Retries and circuit breakers
* Queues and event streams
* Graceful degradation

Read :doc:`System Design <../system_analysis_and_design/system_design>`,
:doc:`Architecture Patterns <../system_analysis_and_design/architecture_patterns>`,
:doc:`Caching <../system_analysis_and_design/caching>`,
:doc:`Event-Driven Systems <../system_analysis_and_design/event_driven_systems>`,
and :doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>`.

Stage 2: Discover, scope, and define value
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Technical Discovery
^^^^^^^^^^^^^^^^^^^

* Workflow mapping
* Data reality check
* Constraint surfacing
* Baseline measurement
* System inventory
* Dataset identification
* Use-case selection
* Success metrics

Read :doc:`System Analysis <../system_analysis_and_design/system_analysis>`,
:doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>`, and
:doc:`Data Analysis Fundamentals <../data_analytics/data_analysis_fundamentals>`.

Scoping and Delivery
^^^^^^^^^^^^^^^^^^^^

* Proof of concept
* Technical product requirements documents (PRDs)
* Build versus customize
* Acceptance criteria
* Pilot and minimum viable product (MVP) definition
* Reference architectures
* Critical path
* Stakeholder demo and client report

Read :doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>`,
:doc:`Planning, Estimation, and Risk
<../project_management_and_professional_ethics/planning_estimation_and_risk>`,
:doc:`Project Life Cycle <../project_management_and_professional_ethics/project_life_cycle>`,
and :doc:`System Design <../system_analysis_and_design/system_design>`.

Value Engineering
^^^^^^^^^^^^^^^^^

* Baselines and key performance indicators (KPIs)
* Total cost of ownership (TCO) modeling
* Proof of value
* Value cases and return on investment (ROI)
* Unit economics
* Adoption and change management

Read :doc:`Planning, Estimation, and Risk
<../project_management_and_professional_ethics/planning_estimation_and_risk>`,
:doc:`Project Control Cycle
<../project_management_and_professional_ethics/project_control_cycle>`, and
:doc:`AI Engineer Roadmap <../ai/roadmap>` for model API unit economics.

Stage 3: Connect infrastructure, data, and enterprise systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cloud and Infrastructure
^^^^^^^^^^^^^^^^^^^^^^^^^

* AWS, Azure, and GCP
* Terraform and infrastructure as code (IaC)
* CI/CD pipelines
* Hybrid and on-premises environments
* Docker and Kubernetes
* Linux and networking
* VPCs and private endpoints
* Air-gapped deployments

Read :doc:`Cloud Fundamentals <../devops/cloud/index>`,
:doc:`AWS <../devops/aws/index>`, :doc:`Azure
<../devops/cloud/azure>`, :doc:`Terraform <../devops/terraform>`,
:doc:`CI/CD <../devops/delivery/cicd>`, :doc:`Docker <../devops/docker>`,
:doc:`Kubernetes <../devops/kubernetes/index>`,
:ref:`Deploying across customer environments <customer-environment-releases>`, and
:doc:`Linux Administration <../devops/linux/index>`.

Data Engineering
^^^^^^^^^^^^^^^^

* ETL and ELT pipelines
* Apache Spark
* Change data capture
* Data governance
* Data modeling
* Snowflake and Databricks
* Kafka and streaming
* Ontology and semantic layer

Read :ref:`Enterprise data synchronization <enterprise-data-synchronization>`,
:doc:`Data Analytics <../data_analytics/index>`,
:doc:`Data Analysis Fundamentals <../data_analytics/data_analysis_fundamentals>`,
:doc:`SQL <../sql/index>`, and :doc:`PostgreSQL Operations
<../postgres/index>`.

Enterprise Integration
^^^^^^^^^^^^^^^^^^^^^^

* OAuth 2.0, OpenID Connect (OIDC), SAML, and single sign-on (SSO)
* CRM and ticketing APIs
* Systems without APIs
* Rate limits and pagination
* Webhooks and event ingestion
* Legacy and SOAP systems
* Computer-use and browser agents
* Customer-hosted infrastructure

Read :ref:`Enterprise identity and tenant authorization <enterprise-tenant-authorization>`,
:doc:`Authentication <../authentication/index>`,
:doc:`Third-Party API Integrations <../backend/third_party_api_examples>`,
:doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`,
:doc:`Agent Protocols <../ai/agent_protocols/index>`, and
:doc:`DevOps and Infrastructure <../devops/index>`.

Stage 4: Build AI workflows
~~~~~~~~~~~~~~~~~~~~~~~~~~~

LLM Internals and APIs
^^^^^^^^^^^^^^^^^^^^^^

* Tokenization
* Sampling parameters
* Tool and function calling
* Prompt caching
* Context windows and KV cache
* Streaming and Server-Sent Events (SSE)
* Constrained decoding
* Reasoning and test-time compute

Read :doc:`AI Engineering Concepts <../ai/ai_engineering_concepts/index>`,
:doc:`AI Engineer Roadmap <../ai/roadmap>`,
:doc:`Function Calling <../ai/agent_protocols/function_calling>`,
:doc:`Prompt Engineering <../ai/prompt_engineering>`, and
:doc:`REST API Design Patterns <../backend/rest_api_design_patterns>`.

Model Selection and Optimization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* Time to first token (TTFT), time per output token (TPOT), and throughput
* Semantic caching
* Quantization
* LoRA fine-tuning
* Model routing
* Batch and flex APIs
* Distillation
* Direct preference optimization (DPO) and reinforcement fine-tuning

Read :doc:`LLM Gateway <../ai/production_rag/llm_gateway>`,
:doc:`Model Quantization <../ai/ai_engineering_concepts/quantization>`,
:doc:`Fine-Tuning <../ai/ai_engineering_concepts/fine_tuning>`,
:doc:`Distillation <../ai/ai_engineering_concepts/distillation>`, and
:doc:`Machine Learning and MLOps Fundamentals
<../devops/machine_learning_for_devops>`.

Context Engineering
^^^^^^^^^^^^^^^^^^^

* Context assembly
* Memory architectures
* Dynamic few-shot selection
* Prompt versioning
* Context rot
* Compaction and summarization
* Dynamic tool loading
* Automated prompt optimization

Read :doc:`Conversation State <../ai/ai_engineering_concepts/conversation_state>`,
:doc:`Prompt Engineering <../ai/prompt_engineering>`,
:doc:`AI Agents <../ai/agents>`, and :doc:`Production RAG
<../ai/production_rag/index>`.

RAG and Retrieval
^^^^^^^^^^^^^^^^^

* Document parsing and optical character recognition (OCR)
* Hybrid search (BM25 and dense retrieval)
* Query rewriting and metadata filters
* Multimodal RAG
* Text-to-SQL
* RAG metrics (RAGAS)
* Chunking strategies
* Re-ranking
* Agentic search
* GraphRAG
* Permission-aware retrieval

Read :doc:`Production RAG <../ai/production_rag/index>`,
:doc:`RAG Retrieval and Generation <../ai/production_rag/retrieval_and_generation>`,
:doc:`Vector Databases <../ai/vector_database/index>`, and
:doc:`Agentic RAG <../ai/agentic_rag>`.

Agents and Orchestration
^^^^^^^^^^^^^^^^^^^^^^^^

* Agent loops
* Reflection and evaluator-optimizer patterns
* Code execution sandboxes
* Durable execution with workflow engines such as Temporal
* Workflow patterns
* Harness engineering
* Multi-agent systems
* Human-in-the-loop controls

Read :doc:`AI Agents <../ai/agents>`,
:doc:`Agent Protocols <../ai/agent_protocols/index>`,
:doc:`Agentic RAG <../ai/agentic_rag>`, and
:ref:`Durable Execution <architecture-durable-execution>`.

MCP and Agent SDKs
^^^^^^^^^^^^^^^^^^

* MCP servers
* Sampling and roots
* Agent2Agent (A2A) protocol
* Subagents
* Tools, resources, and prompts
* MCP transports
* Agent skills
* Scoped tool credentials

Read :doc:`Model Context Protocol (MCP)
<../ai/agent_protocols/mcp>`, :doc:`MCP Servers and Security
<../ai/agent_protocols/mcp_servers_and_security>`,
:doc:`Agent Interaction Patterns <../ai/agent_protocols/agent_interaction>`,
and :doc:`AI Agents and Reusable Skills <../ai/agents>`.

Stage 5: Evaluate behavior and manage risk
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Evaluations
^^^^^^^^^^^

* Error analysis
* Failure taxonomies
* Simulated users
* Code-based graders
* Binary pass/fail criteria
* Trajectory evaluations
* Open and axial coding
* Synthetic evaluation data
* Golden datasets
* LLM-as-a-judge
* Regression suites in CI
* Drift detection

Read :ref:`Evaluating an LLM application release <llm-application-release-evaluation>`,
:doc:`Production RAG Operations <../ai/production_rag/operations>`,
:doc:`AI Engineer Roadmap <../ai/roadmap>`,
:doc:`Practical AI Workflows <../ai/practical_ai_workflows>`, and
:doc:`Model Evaluation <../data_analytics/model_evaluation>`.

Guardrails and Safety
^^^^^^^^^^^^^^^^^^^^^

* Layered guardrails
* Personally identifiable information (PII) redaction
* Groundedness and citation checks
* Topic and policy guards
* Prompt injection defense
* Output validation
* Least-privilege tool access
* Red-teaming

Read :doc:`Output Reliability <../ai/ai_engineering_concepts/output_reliability>`,
:doc:`Prompt Injection Security <../ai/ai_engineering_concepts/prompt_injection_security>`,
:doc:`MCP Servers and Security <../ai/agent_protocols/mcp_servers_and_security>`,
:doc:`Backend Security <../backend/web_security_threats>`, and
:doc:`Vulnerability Assessment and Penetration Testing <../devops/vapt>`.

Security and Compliance
^^^^^^^^^^^^^^^^^^^^^^^

* Identity and access management (IAM) and role-based access control (RBAC)
* Secrets management
* Data residency
* GDPR and the EU AI Act
* Encryption in transit and at rest
* Audit logging
* HIPAA, SOC 2, and PCI DSS
* Security reviews

Read :doc:`Authentication <../authentication/index>`,
:doc:`DevSecOps and Software Supply Chain Security <../devops/security>`,
:doc:`Backend Security <../backend/web_security_threats>`, and
:doc:`Engineering Ethics and Conduct
<../project_management_and_professional_ethics/engineering_ethics_and_conduct>`.
Map legal and compliance controls to the customer, jurisdiction, data, and
contract in scope; the labels here are topics to investigate, not compliance
advice.

Stage 6: Ship, operate, and improve
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Observability
^^^^^^^^^^^^^

* Distributed tracing
* Trace-based debugging
* Latency service-level objectives (SLOs)
* Root cause analysis
* OpenTelemetry
* Token and cost monitoring
* User feedback signals
* Incident response

Read :doc:`Observability <../devops/observability>`,
:doc:`Production RAG Operations <../ai/production_rag/operations>`,
:doc:`LLM Gateway <../ai/production_rag/llm_gateway>`, and
:doc:`DevOps <../devops/index>`.

Production Deployment
^^^^^^^^^^^^^^^^^^^^^

* Self-hosted inference with runtimes such as vLLM and SGLang
* Canary and blue-green deployments
* Shadow traffic
* Autoscaling
* Continuous batching and PagedAttention
* Feature flags
* Load benchmarking
* Customer-operable handover

Read :doc:`Machine Learning and MLOps Fundamentals
<../devops/machine_learning_for_devops>`, :doc:`CI/CD
<../devops/delivery/cicd>`, :doc:`Docker <../devops/docker>`,
:doc:`Kubernetes <../devops/kubernetes/index>`, and
:doc:`Production Launch Checklist <../backend/production_launch_checklist>`.

Product Feedback Loop
^^^^^^^^^^^^^^^^^^^^^

* Reusable accelerators
* Contributions to the core product
* Playbooks and templates
* Field feedback to research
* Surfacing platform gaps

Read :doc:`Practical AI Workflows <../ai/practical_ai_workflows>`,
:doc:`Project Control Cycle
<../project_management_and_professional_ethics/project_control_cycle>`,
:doc:`DevOps <../devops/index>`, and :doc:`Project Ideas <../ideas/index>`.

Technical Evaluation and Applied Skills
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* Problem decomposition and scoping
* Contextual implementation and scripting
* AI workflow orchestration
* Systematic debugging and triage
* System design and failure modeling
* Applied demonstration and proof of concept

Practice with :doc:`API Architecture Reference: Fundamentals and HTTP Semantics <../backend/api_architecture>`,
:doc:`Backend and System Design Topics
<../system_analysis_and_design/backend_and_system_design_topics>`,
:doc:`AI Engineer Roadmap <../ai/roadmap>`, and a hands-on project from
:doc:`Project Ideas <../ideas/index>`.

Portfolio
^^^^^^^^^

* Production system walkthrough
* Evaluation suite write-up
* Post-mortem write-up
* MCP server connected to a real system
* Agent with durable state
* A product built from zero to first use

Use :doc:`Project Ideas <../ideas/index>`,
:doc:`Practical AI Workflows <../ai/practical_ai_workflows>`,
:doc:`AI Agents <../ai/agents>`, and :doc:`MCP Servers and Security
<../ai/agent_protocols/mcp_servers_and_security>` to choose a scoped project.
Document the problem, constraints, architecture, evaluation, deployment,
operational evidence, and what you would improve next.

Related Topics
--------------

* :doc:`Software Engineering <index>`
* :doc:`AI Engineer Roadmap <../ai/roadmap>`
* :doc:`System Design Roadmap <../system_analysis_and_design/roadmap>`
* :doc:`Project Ideas <../ideas/index>`
