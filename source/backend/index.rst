Backend Development
===================

.. figure:: assets/backend-development-roadmap-topic-map.svg
   :alt: A client request passes through routing, authentication, and validation, then domain logic.
         Domain logic accesses data stores, caches, queues, or external services. Serialized status
         and data return through the API boundary.
   :align: center
   :width: 100%
   :class: topic-infographic

   Follow the request across API, domain, and dependency boundaries.

Backend development focuses on server-side architecture, API design, data modeling,
and application reliability.

This section provides practical references for building, integrating, and maintaining
production-oriented backend systems.

Choose a path
-------------

.. container:: start-here

   * :doc:`Learn the request path <../networking/server_request_lifecycle>`
     Understand how frameworks,
     application logic, data stores, and infrastructure cooperate.
   * :doc:`API Engineering Roadmap <api>`
     Master the 8-stage progression across API foundations, protocols, security,
     design patterns, documentation, testing, gateways, and implementation frameworks.
   * :doc:`Choose a framework <overview>`
     Compare server runtimes,
     data access, and framework responsibilities.
   * :doc:`Master concurrency and synchronization <concurrency>`
     Prevent race conditions, deadlocks, lost updates, and duplicate mutations across
     in-memory and distributed systems.
   * :doc:`Prepare a release <shipping_checklist>`
     Verify security, data,
     performance, observability, deployment, and rollback readiness.
   * :doc:`Verify pre-launch gates <production_launch_checklist>`
     Execute adversarial checks across database rules, secret leaks, spend limits,
     payments, email deliverability, and backup restores.

Backend learning path
---------------------

Follow the stages in order when you are learning. If you are solving a production
problem, jump directly to the relevant guide.

1. Build foundations with :doc:`programming concepts <../programming/index>`,
   :doc:`networking <../networking/index>`, and :doc:`Git <../git/index>`.
2. Learn :doc:`SQL <../sql/index>` and :doc:`PostgreSQL <../postgres/index>`
   before working through ORM-backed examples.
3. Trace the :doc:`backend request path <overview>`, follow the
   :doc:`API Engineering Roadmap <api>`, and refine contracts with
   :doc:`REST design patterns <rest_api_design_patterns>`.
4. Understand :doc:`authentication and authorization <../authentication/index>`
   and common :doc:`backend security vulnerabilities <web_security_threats>`. Build a
   browser-based login with :doc:`PHP <php/index>`, or build APIs with
   :doc:`Django <django/index>`, :doc:`FastAPI <fastapi/index>`, or
   :doc:`Spring Boot <spring_boot/index>`.
5. Add :doc:`third-party integrations <third_party_api_examples>` only when
   the application needs them. Use the :doc:`shipping checklist <shipping_checklist>`
   before deployment.
6. After operating a working application, study :doc:`database choices <../system_analysis_and_design/database>`,
   :doc:`caching <../system_analysis_and_design/caching>`,
   :doc:`Redis in-memory architecture <../system_analysis_and_design/redis>`,
   :doc:`event-driven work <../system_analysis_and_design/event_driven_systems>`,
   and :doc:`system design <../system_analysis_and_design/system_design>`.

Browse backend guides
---------------------

.. toctree::
   :maxdepth: 1

   overview
   api
   api_architecture
   rest_api_design_patterns
   api_performance_and_async_workflows
   api_design_case_studies
   concurrency
   ../authentication/index
   web_security_threats
   php/index
   django/index
   fastapi/index
   spring_boot/index
   third_party_api_examples
   shipping_checklist
   production_launch_checklist

Related Guides
--------------

- :doc:`API Performance, Large Payloads, and Asynchronous Operations <api_performance_and_async_workflows>`
- :doc:`Production API Design Case Studies <api_design_case_studies>`
- :doc:`Backend Concurrency and Synchronization <concurrency>`
- :doc:`Production Launch Checklist <production_launch_checklist>`
- :doc:`Shipping Checklist <shipping_checklist>`
- :doc:`System Design <../system_analysis_and_design/system_design>`
- :doc:`Redis Architecture and Data Structures <../system_analysis_and_design/redis>`
- :doc:`SQL <../sql/index>`
- :doc:`PostgreSQL <../postgres/index>`
- :doc:`Authentication <../authentication/index>`
- :doc:`Backend Security Vulnerabilities <web_security_threats>`
- :doc:`Django <django/index>`
- :doc:`FastAPI <fastapi/index>`
- :doc:`Spring Boot <spring_boot/index>`
- :doc:`Django Query Filters <django/query_filters>`
