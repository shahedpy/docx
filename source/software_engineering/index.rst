Software Engineering
====================

Guides to software development concepts, methodologies, and practices. Start
with the :ref:`software-development-life-cycle` to see how teams plan, build,
test, and deliver software, then compare how different models organize that work.

.. toctree::
   :maxdepth: 1

   software_developer_vs_software_engineer
   sdlc_models
   forward_deployed_engineering

Software development and software engineering
----------------------------------------------

**Software development** is the work of creating and changing software.
**Software engineering** applies systematic methods to that work, including
requirements, design, implementation, verification, operation, and maintenance
under constraints such as reliability, security, cost, and maintainability.

Job titles such as *software developer* and *software engineer* are not
defined consistently across employers. Their day-to-day work often overlaps:
both may design features, write code, review changes, test behavior, and
support production systems. A small team may have one person doing all of
these tasks; a larger organization may divide them among specialists. Choose
roles by the work and responsibility a team needs, rather than assuming a
universal boundary between the titles.

For an in-depth comparison of execution scopes, problem-solving depth, non-functional
attributes, and organizational career dynamics, see
:doc:`Software Developer vs. Software Engineer <software_developer_vs_software_engineer>`.
For broader lifecycle practices, see :doc:`SDLC models <sdlc_models>` and
:doc:`DevOps <../devops/index>`.

For a customer-facing engineering path that connects discovery, system
integration, AI, production delivery, and product feedback, see the
:doc:`Forward Deployed Engineering Roadmap <forward_deployed_engineering>`.
It includes a :ref:`customer delivery workflow <fde-delivery-workflow>` and a
:ref:`support ticket-routing pilot <fde-pilot-to-handover>`.

Testing Basics
--------------

Test behavior at the smallest useful boundary, then check that connected
parts work together. A **unit test** checks a small function or component; an
**integration test** checks cooperation with a database, API, or other
dependency; an **end-to-end test** checks a complete user workflow. These
layers answer different questions and should not repeat the same assertion
without a reason.

For a new feature, record the expected result, an invalid or failure case,
and a boundary case. Run relevant tests locally before merging, and run a
repeatable test suite in CI. A passing test does not prove every possible
input is correct, so review the behavior and assumptions as well. For
complete test levels, test management, and automation frameworks, see
:doc:`Software Testing and Quality Assurance <../software_testing/index>`.
See :doc:`Build a Small, Verifiable Project <../programming/build_real_projects>`
for a first project and :doc:`Backend Shipping Checklist
<../backend/shipping_checklist>` for release checks.

Related Topics
--------------

- :doc:`Backend Development <../backend/index>` → :doc:`Django
  <../backend/django/index>` → Model Design:
  :doc:`Designing a Reusable Django Base Model <../backend/django/model_base>`
- :doc:`Software Testing and Quality Assurance <../software_testing/index>`
- :doc:`Languages and Core Concepts <../programming/index>`
- :doc:`System Analysis and Design <../system_analysis_and_design/index>`
- :doc:`DevOps <../devops/index>`
