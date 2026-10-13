.. _test-automation:

Test Automation
===============

Test automation uses scripts and tools to execute checks, compare actual
behavior with expected results, and report outcomes. It is most useful for
repeatable checks that provide fast, dependable feedback. Human-led exploratory
testing remains useful for investigating behavior that is difficult to
describe in advance.

Choose What to Automate
-----------------------

Prioritize checks that are repeated often, have clear expected outcomes and
are practical to run reliably. Consider the cost of writing and maintaining a
check as well as the cost of manual repetition.

Good candidates often include:

- Unit and component checks for business rules and boundary conditions.
- Stable integration checks for important service contracts.
- A small set of end-to-end checks for critical user workflows.
- Regression checks for previously fixed defects.
- Data validation and compatibility checks that would be tedious to repeat.

Keep exploratory work, visual judgement and one-off investigations manual
when automation would be fragile or provide little repeatable value.

Build Reliable Automated Checks
-------------------------------

An automated check should prepare its own starting state, perform a clear
action and assert an observable result. Keep checks independent so one failure
does not cause unrelated tests to fail.

- Use controlled test data and clean up state that the test creates.
- Replace external services with test doubles when testing a unit; use real
  dependencies when their behavior is the subject of an integration test.
- Avoid order-dependent tests, shared mutable state and arbitrary sleeps.
- Use explicit waits for observable conditions in asynchronous systems.
- Keep credentials and production data out of test source and logs.
- Report failures with enough context to reproduce them.
- Keep flaky checks visible and fix their cause instead of retrying them
  until they pass.

Python and Django Commands
--------------------------

For a Python project using pytest, place tests in the configured test
directories and run them from the project environment:

.. code-block:: bash

   python -m pytest

To stop after the first failure while diagnosing a suite:

.. code-block:: bash

   python -m pytest --maxfail=1

Django projects can use Django's test runner:

.. code-block:: bash

   python manage.py test

Run one application's tests by naming its module path:

.. code-block:: bash

   python manage.py test billing.tests

Use the project's documented environment and settings. Tests that require a
database, browser or external service should declare those requirements so a
developer or continuous integration runner can prepare them consistently.

Run Checks in Continuous Integration
-------------------------------------

Run fast, isolated checks on each change and reserve slower integration or
end-to-end suites for the jobs that can provide the required environment.
Publish test reports and preserve useful failure output. A green job is
meaningful only when it executed the intended suite against the intended
revision.

1. Install pinned project dependencies in a clean environment.
2. Apply required test configuration and create isolated test data.
3. Run formatting, static analysis and fast automated tests.
4. Run integration or browser suites with their declared services and
   configuration.
5. Upload reports and logs when a job fails.
6. Prevent release steps from proceeding when required checks fail.

Do not hide failures with broad exception handling or unconditional retries.
If a test is temporarily quarantined, record its owner, reason and review date
so it does not silently disappear from release evidence.

For examples of pytest unit checks and test doubles, see
:doc:`unit_and_component_testing`. For test automation planning and its
trade-offs, see :doc:`test_management`.

Related Topics
--------------

- :doc:`unit_and_component_testing` — tests for individual units and
  components.
- :doc:`integration_testing` — checks for interactions across components.
- :doc:`release_testing` — release criteria and candidate evaluation.
