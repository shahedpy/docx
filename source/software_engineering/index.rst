Software Engineering
====================

Guides to software development concepts, methodologies, and practices. Start
with the development life cycle to compare how teams plan, build, test, and
deliver software.

.. toctree::
   :maxdepth: 1

   sdlc_models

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
input is correct, so review the behavior and assumptions as well. See
:doc:`Build a Small, Verifiable Project <../programming/build_real_projects>`
for a first project and :doc:`Backend Shipping Checklist
<../backend/shipping_checklist>` for release checks.

Related Topics
--------------

- :doc:`Programming Fundamentals <../programming/index>`
- :doc:`System Analysis and Design <../system_analysis_and_design/index>`
- :doc:`DevOps <../devops/index>`
