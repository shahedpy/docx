.. _software-testing:

Software Testing and Quality Assurance
=======================================

.. figure:: assets/test-levels-pyramid.svg
   :alt: A testing pyramid showing four levels of software testing from bottom to top: Unit and Component Testing, Integration Testing, System Testing, and Acceptance Testing.
   :align: center
   :width: 100%
   :class: topic-infographic

   Test early, test often: scope increases upward while defect remediation costs increase toward the top.

A practical guide to software quality, testing techniques and test management.
Start with quality fundamentals, learn how to design and execute tests at
every level, and finish with release evidence, user acceptance and automation.

.. toctree::
   :maxdepth: 1

   software_quality
   testing_fundamentals
   test_management
   unit_and_component_testing
   integration_testing
   api_testing/index
   system_testing
   release_testing
   user_acceptance_testing
   test_automation

Recommended reading order
-------------------------

1. **Understand what quality means.** Read :doc:`software_quality` to learn
   the five views, six quality attributes, QA and QC, and the difference
   between static and dynamic assessment.
2. **Learn testing terminology.** Continue with :doc:`testing_fundamentals`
   for test scenarios and cases, errors, faults, failures, and black-box and
   white-box approaches.
3. **Manage the testing process.** Start with the
   :ref:`software-testing-life-cycle`, then use :doc:`test_management` for
   risk-based design, defect tracking, environments, metrics, and test oracles.
4. **Test small parts first.** Follow :doc:`unit_and_component_testing` for
   unit isolation, mocks, stubs, interface testing and test-driven
   development.
5. **Combine parts carefully.** Read :doc:`integration_testing` for
   incremental strategies, interface contracts and hardware–software
   integration.
6. **Test service interfaces.** Continue with :doc:`api_testing/index` to
   design requests, check API responses and verify resulting state against a
   documented contract. Its focused guides cover tools, security, performance,
   advanced scenarios, and practical edge-case testing.
7. **Evaluate the complete system.** Use :doc:`system_testing` for
   functional and non-functional tests, smoke and sanity checks, workload
   models, stress, stability, reliability, regression, documentation and
   regulatory testing.
8. **Decide whether to release.** Apply :doc:`release_testing` for
   requirements-based and scenario testing, exploratory and ad-hoc testing,
   security and compatibility checks, performance evidence and release
   decisions.
9. **Confirm fitness for use.** Read :doc:`user_acceptance_testing` for
   alpha and beta testing, UAT, BAT, acceptance criteria and sign-off.
10. **Automate the repeatable work.** Follow :doc:`test_automation` for
    assertions, Python and Django testing examples, and checks in CI pipelines.

Testing and Debugging Tools
---------------------------

The tools below provide different kinds of feedback. Choose them to match
the application, test scope, browser coverage, and production monitoring
needs.

.. figure:: assets/testing-tools-feedback-scope.svg
   :alt: Four tool groups cover code checks, browser workflows, browser compatibility and performance, and deployed error signals. A right-pointing arrow marks broader feedback scope from code behavior toward runtime signals; it is not a required test sequence.
   :align: center
   :width: 100%
   :class: topic-infographic

   Add feedback at the layer where a failure can be reproduced and understood.

* `Jest <https://jestjs.io/>`__, `Vitest <https://vitest.dev/>`__, and
  `Testing Library <https://testing-library.com/>`__ support JavaScript and
  UI-focused automated tests.
* `Playwright <https://playwright.dev/>`__ and
  `Cypress <https://www.cypress.io/>`__ automate browser workflows.
  `Testing Playground <https://testing-playground.com/>`__ helps inspect
  accessible queries for Testing Library.
* `BrowserStack <https://www.browserstack.com/>`__ runs browser and device
  checks across hosted environments. `Chrome DevTools
  <https://developer.chrome.com/docs/devtools/>`__ helps inspect browser
  behavior and performance. `PageSpeed Insights
  <https://pagespeed.web.dev/>`__ audits page performance.
* `Sentry <https://sentry.io/>`__ captures and groups application errors for
  investigation.

Related topics
--------------

- :doc:`SDLC Models <../software_engineering/sdlc_models>` — the V-model
  pairs development and test activities.
- :doc:`Software Engineering <../software_engineering/index>` — broader
  engineering practices and terminology.
- :doc:`Backend Shipping Checklist <../backend/shipping_checklist>` —
  release checks for web applications.
- :doc:`Build Real Projects <../programming/build_real_projects>` — first
  project with basic testing guidance.
