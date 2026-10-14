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
   interactions.
4. :doc:`Design the system <system_design>`. Set architecture and
   data boundaries, design APIs and asynchronous work, and account for
   scale, reliability, and security.
5. :doc:`Practice with design questions <interview_questions>`.
   Explain assumptions, trade-offs, and how the design would be verified.

.. toctree::
   :maxdepth: 1

   system_analysis
   software_requirements_specification
   modeling
   system_design

Related foundations
-------------------

- :doc:`Software development life cycle models <../software_engineering/sdlc_models>`
  describe how teams revisit requirements, design, implementation, and testing.
- :doc:`Backend development <../backend/index>` provides implementation context
  for APIs, authentication, and data access.
