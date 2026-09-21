Backend Development
===================

.. figure:: assets/backend-development-roadmap-topic-map.svg
   :alt: Backend Request Path showing Client, API layer, Domain logic, Data and services, Response
   :align: center
   :width: 100%
   :class: topic-infographic

   Reliable backends make every boundary observable, secure, and testable.

Backend development focuses on server-side architecture, API design, data modeling,
and application reliability.

This section provides practical references for building, integrating, and maintaining
production-oriented backend systems.

Roadmap
-------

1. Terminal Basics
2. How the Internet Works
3. HTTP/HTTPS
4. DNS
5. SSH
6. Pick One Language (Node.js, Python, Go, etc.)
7. REST APIs
8. SQL Basics
9. PostgreSQL
10. MongoDB
11. Redis
12. ORMs
13. Resource modeling
14. GraphQL
15. Authentication & Authorization
16. JWT
17. Rate Limiting
18. Git
19. Docker
20. CI/CD
21. Linux Basics
22. Cloud Basics
23. Caching
24. Message Queues
25. Load Balancing
26. Microservices
27. Scalability

Python Backend API Track
------------------------

Use this track when the goal is backend API development with Python:

1. Python fundamentals, functions, OOP, and file handling.
2. Git and GitHub for version control, branches, and pull requests.
3. HTML, CSS, and Bootstrap basics for server-rendered pages and admin-facing
   UI work.
4. Django fundamentals: project structure, URLs, views, templates, ORM,
   migrations, forms, authentication, and admin.
5. Database work with SQLite for local practice, then PostgreSQL or MySQL for
   production-oriented projects.
6. A complete Django project with authentication, media/static files, carts or
   workflow state, and deployment notes.
7. Docker and cloud deployment basics.
8. Django REST Framework for serializers, permissions, viewsets, routers,
   filtering, pagination, JWT, and browsable API workflows.
9. FastAPI for typed request and response models, dependency injection,
   middleware, token authentication, and async-ready endpoints.
10. Portfolio projects that include tests, API documentation, environment
    variables, logging, and a clear deployment path.

.. toctree::
   :maxdepth: 2
   :caption: Backend Foundations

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
