System Design
=============

Design systems around traffic, data, component boundaries, and failure.
Use these guides to compare trade-offs and explain how a system behaves as it
grows.

Start with :doc:`system analysis <../system_analysis_and_design/system_analysis>`
and :doc:`modeling <../system_analysis_and_design/modeling>` to define the
problem and boundaries. Then follow the :doc:`backend application path
<../backend/index>` and learn :doc:`SQL <../sql/index>`,
:doc:`networking <../networking/index>`, and basic :doc:`operations
<../devops/index>`. These guides use those concepts to reason about scale and
failure.

.. _foundations-and-architecture:

Design foundations
------------------

.. toctree::
   :maxdepth: 1

   ../backend/system_design

.. _asynchronous-processing:

Architecture and distributed behavior
-------------------------------------

.. toctree::
   :maxdepth: 1

   ../backend/architecture_patterns
   ../backend/event_driven_systems

Data and performance
--------------------

.. toctree::
   :maxdepth: 1

   ../backend/database
   ../backend/caching

Interfaces, reliability, and security
-------------------------------------

After choosing component and data boundaries, refine the
:doc:`API contract <../backend/rest_api_design_patterns>`, define
:doc:`authentication and authorization <../authentication/index>`, and use the
:doc:`shipping checklist <../backend/shipping_checklist>` to review failure
handling, security, observability, and recovery. Revisit the requirements
when a design trade-off changes a promised behavior or quality target.

.. _interview-practice:

.. _learning-and-reference:

Synthesis and practice
----------------------

.. toctree::
   :maxdepth: 1

   ../programming/engineering_concepts
   ../backend/interview_questions

Related Guides
--------------

- :doc:`Load balancing and reverse proxies <../networking/load_balancing>`
- :doc:`CDNs and edge caching <../networking/cdn>`
- :doc:`API fundamentals <../backend/api>`
- :doc:`Backend Development <../backend/index>`
