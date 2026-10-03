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

   * :doc:`Learn the request path <overview>`
     Understand how frameworks,
     application logic, data stores, and infrastructure cooperate.
   * :doc:`Design an API <api>`
     Work with resources, methods, status codes,
     authentication, pagination, and errors.
   * :doc:`Choose an architecture <architecture_patterns>`
     Compare boundaries,
     deployment units, failure handling, and consistency trade-offs.
   * :doc:`Prepare a release <shipping_checklist>`
     Verify security, data,
     performance, observability, deployment, and rollback readiness.

Backend learning path
---------------------

Follow the stages in order when you are learning. If you are solving a production
problem, jump directly to the relevant guide.

1. Build foundations with :doc:`programming concepts <../programming/index>`,
   :doc:`networking <../networking/index>`, and :doc:`Git <../git/index>`.
2. Learn :doc:`SQL <../sql/index>`, :doc:`PostgreSQL <../postgres/index>`, and
   how to :doc:`choose a database <database>` from query and consistency needs.
3. Trace the :doc:`backend request path <overview>` and design a predictable
   :doc:`API contract <api>`.
4. Build with :doc:`Django <django/index>` or :doc:`FastAPI <../fastapi/index>`,
   then apply :doc:`authentication and authorization <../authentication/index>`.
5. Add :doc:`caching <caching>`, :doc:`event-driven work <event_driven_systems>`,
   and :doc:`third-party integrations <third_party_api_examples>` only when the
   system requires them.
6. Validate the design with :doc:`system design concepts <system_design>` and
   the :doc:`backend shipping checklist <shipping_checklist>` before deployment.

Browse backend guides
---------------------

.. toctree::
   :maxdepth: 1

   overview
   database
   caching
   system_design
   event_driven_systems
   architecture_patterns
   django/index
   api
   third_party_api_examples
   rest_api_design_patterns
   shipping_checklist
   interview_questions

Related Guides
--------------

- :doc:`SQL <../sql/index>`
- :doc:`PostgreSQL <../postgres/index>`
- :doc:`Authentication <../authentication/index>`
- :doc:`Django <django/index>`
- :doc:`FastAPI <../fastapi/index>`
- :doc:`Django Query Filters <django/query_filters>`
