System Analysis and Design
==========================

Start with the problem a system must solve, make its requirements testable,
and model its boundaries before choosing components and infrastructure.
Use the guides in this order for a first pass; return to earlier decisions
when new constraints or evidence appear.

1. :doc:`Understand the problem and requirements <system_analysis>`.
   Identify stakeholders, scope, expected behavior, quality targets, and
   feasibility risks.
2. :doc:`Specify the software requirements <software_requirements_specification>`.
   Record testable behavior, quality targets, interfaces, and traceability.
3. :doc:`Model the system <modeling>`. Choose diagrams that answer specific
   questions about users, data movement, data relationships, or component
   interactions, including :ref:`Use Case Diagrams <use-case-diagram>` for
   behavioral scope and :ref:`Class Diagrams <class-diagram>` for domain contracts.
4. :doc:`Follow the engineering roadmap <roadmap>`. Master the 4-phase, 20-milestone
   curriculum from hardware and networking to distributed consensus and cloud tiers.
5. :doc:`Design the system <system_design>`. Set architecture and
   data boundaries, design APIs and asynchronous work, and account for
   scale, reliability, and security.
6. :doc:`Master core system design concepts <system_design_concepts>`.
   Review foundational building blocks, analogies, architectural trade-offs,
   and scenario-based design exercises.
7. :doc:`Scale and organize database workloads <database>`. Compare query and
   schema improvements with caching, replication, and sharding before adding
   distributed complexity.
8. :doc:`Explore backend and system design topics <backend_and_system_design_topics>`.
   Explain assumptions, trade-offs, and how the design would be verified.

.. toctree::
   :maxdepth: 1

   roadmap
   system_analysis
   software_requirements_specification
   modeling
   system_design
   system_design_concepts

System design topics
--------------------

Use the canonical guide for each design concern. These links point to the
pages that explain the topic in detail; they avoid maintaining duplicate
copies of the same guidance.

.. list-table:: System design topic guide
   :header-rows: 1
   :widths: 35 65

   * - Topic
     - Canonical guide
   * - System design curriculum and learning roadmap
     - :doc:`System Design Roadmap <roadmap>`
   * - Foundational building blocks and architectural matrix
     - :doc:`System Design Core Concepts <system_design_concepts>`
   * - Requirements and scope
     - :doc:`System Analysis <system_analysis>` and the
       :doc:`Software Requirements Specification <software_requirements_specification>`
   * - System modeling, Use Case, and Class diagrams
     - :doc:`Modeling and Diagrams <modeling>`
   * - Capacity estimation and performance planning
     - :ref:`Capacity Planning and Performance Optimization <system-design-capacity-planning>`
   * - API and interface design
     - :doc:`REST API Design Patterns <../backend/rest_api_design_patterns>` and
       :doc:`HTTP <../networking/http>`
   * - Server-Driven UI and dynamic client schemas
     - :doc:`Server-Driven UI (SDUI) <../frontend/server_driven_ui>`
   * - Advanced load balancing and traffic management
     - :doc:`Load Balancing and Reverse Proxies <../networking/load_balancing>`
   * - Modular monoliths and microservices
     - :ref:`Modular Monolith <architecture-modular-monolith>` and
       :doc:`Microservices <microservices>`
   * - CQRS and read projections
     - :ref:`Command Query Responsibility Segregation <architecture-cqrs>`
   * - API gateways and service meshes
     - :ref:`API Gateways and Service Meshes <architecture-api-gateway-and-service-mesh>`
   * - Caching strategies
     - :doc:`Caching <caching>`
   * - Redis architecture, data structures, and operations
     - :doc:`Redis Architecture and Data Structures <redis>`
   * - CDN, edge caching, and edge computing
     - :doc:`CDNs and Edge Computing <../networking/cdn>` and :doc:`Caching <caching>`
   * - Database models and indexing
     - :doc:`Database <database>` and :ref:`SQL indexes <sql-indexes>`
   * - Database scaling, partitioning, and sharding
     - :ref:`Database scaling strategies <database-scaling-strategies>`,
       :ref:`Table Partitioning <database-table-partitioning>`, and
       :ref:`Sharding <system-design-sharding>`
   * - Consistency models and the CAP theorem
     - :ref:`Consistency Models and CAP <system-design-consistency-models>`
   * - Concurrency control, locking primitives, and idempotency
     - :doc:`Backend Concurrency and Synchronization <../backend/concurrency>`
   * - Data replication and disaster recovery
     - :ref:`Replication <system-design-replication>` and :doc:`backup and disaster recovery <../devops/backup_recovery>`
   * - Distributed ID generation
     - :ref:`Distributed ID Generation <system-design-distributed-id-generation>`
   * - Event-driven architecture and streaming
     - :doc:`Event-Driven Systems <event_driven_systems>`
   * - Background jobs and reliable messaging
     - :doc:`Event-Driven Systems <event_driven_systems>`
   * - File and object storage
     - :ref:`Object Storage <system-design-object-storage>`
   * - Rate limiting and traffic shaping
     - :doc:`Rate Limiting <rate_limiting>`
   * - Authentication, authorization, and security
     - :doc:`Authentication <../authentication/index>` and :doc:`API security patterns <../backend/rest_api_design_patterns>`
   * - Monitoring, logging, and distributed tracing
     - :doc:`Observability <../devops/observability>`
   * - Resilience and fault-tolerance patterns
     - :ref:`Resilience Patterns <architecture-resilience-patterns>`
   * - Distributed transactions and sagas
     - :ref:`Distributed Transactions and Sagas <architecture-distributed-transactions-and-sagas>`
   * - Durable workflow recovery
     - :ref:`Durable Execution <architecture-durable-execution>`
   * - Capacity planning and performance optimization
     - :ref:`Capacity Planning and Performance Optimization <system-design-capacity-planning>`

Related foundations
-------------------

- :doc:`Software development life cycle models <../software_engineering/sdlc_models>`
  describe how teams revisit requirements, design, implementation, and testing.
- :doc:`Backend development <../backend/index>` provides implementation context
  for APIs, authentication, and data access.
