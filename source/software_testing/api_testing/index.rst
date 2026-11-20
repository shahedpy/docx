.. _api-testing:

API Testing
===========

API testing checks whether a service honors its published interface contract.
A useful test verifies the response and the resulting state, then records
enough evidence to explain a failure without exposing credentials or personal
data.

.. figure:: assets/api-testing-evidence-model.svg
   :alt: A test case sends a request through an API operation and checks four
         kinds of evidence: response status and shape, persisted state,
         identity and access rules, and operational behavior such as latency
         and rate limits.
   :align: center
   :width: 100%
   :class: topic-infographic

   A status code is one part of the evidence; validate the response, effects,
   access rules, and operating limits too.

Use this guide to plan API-specific checks and analyze practical edge-case scenarios.
The neighboring references own the broader concepts: see
:doc:\`HTTP <../../networking/http>\` for message semantics,
:doc:\`REST API Design Patterns <../../backend/rest_api_design_patterns>\`
for resource and method design, and :doc:\`Authentication
<../../authentication/index>\` for credential and identity concepts.

.. toctree::
   :maxdepth: 1

   test_design_and_validation
   tools_and_automation
   security_and_performance
   advanced_scenarios
   test_scenarios

Suggested reading order
-----------------------

1. Start with :doc:\`test_design_and_validation\` to choose cases and compare
   each response and state change with its contract.
2. Continue with :doc:\`tools_and_automation\` to select a client, organize
   reusable requests, and run checks from a command line or CI pipeline.
3. Apply :doc:\`security_and_performance\` to access boundaries, protected
   data, workload, latency, and failure behavior.
4. Use :doc:\`advanced_scenarios\` for versioning, pagination, rate limits,
   caching, asynchronous operations, and webhooks.
5. Review :doc:\`test_scenarios\` for API-testing design strategies and practical
   edge cases. For general API architecture and HTTP semantics, see
   :doc:\`API Architecture Reference: Fundamentals and HTTP Semantics <../../backend/api_architecture>\`.

Related Topics
--------------

- :doc:\`Testing Fundamentals <../testing_fundamentals>\` — test cases,
  coverage, defects, and test oracles.
- :doc:\`Integration Testing <../integration_testing>\` — verify boundaries
  between components and services.
- :doc:\`Test Automation <../test_automation>\` — structure repeatable
  automated checks and their CI evidence.
- :doc:\`System Testing <../system_testing>\` — plan system-level performance,
  reliability, and compatibility testing.
