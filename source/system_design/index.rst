System Design
=============

Design systems around traffic, data, component boundaries, and failure.
Use these guides to compare trade-offs and explain how a system behaves as it
grows.

Before starting, follow the :doc:`backend application path <../backend/index>`
and learn :doc:`SQL <../sql/index>`, :doc:`networking <../networking/index>`,
and basic :doc:`operations <../devops/index>`. These guides use those
concepts to reason about scale and failure.

.. _foundations-and-architecture:

Design foundations
------------------

.. toctree::
   :maxdepth: 1

   ../backend/system_design

Data and performance
--------------------

.. toctree::
   :maxdepth: 1

   ../backend/database
   ../backend/caching

.. _asynchronous-processing:

Distributed behavior and architecture
-------------------------------------

.. toctree::
   :maxdepth: 1

   ../backend/event_driven_systems
   ../backend/architecture_patterns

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
- :doc:`REST API design patterns <../backend/rest_api_design_patterns>`
- :doc:`Backend Development <../backend/index>`
