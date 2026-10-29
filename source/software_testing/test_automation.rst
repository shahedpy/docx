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

.. list-table:: Manual vs. automated testing suitability
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 38 37

   * - Testing aspect
     - Best suited for manual testing
     - Best suited for automated testing
   * - Test focus
     - Exploratory testing, visual styling, UX feel and new features under design flux.
     - Repetitive regression tests, API contract checks, boundary calculations and load tests.
   * - Oracles
     - Subjective or nuanced human judgement (e.g. "Does this layout feel intuitive?").
     - Exact, machine-verifiable assertions (e.g. status code 200, balance = 400).
   * - Execution frequency
     - Executed once or infrequently during initial exploration.
     - Executed repeatedly with every code commit or nightly build cycle.
   * - Cost profile
     - Low initial setup; constant ongoing cost per manual execution.
     - High initial script development and maintenance; negligible execution cost per run.

.. _automation-break-even-analysis:

Automation Break-Even and Cost-Benefit Analysis
-----------------------------------------------

Automating a test is an engineering investment. A simple economic model determines
the **break-even point**—the number of test execution cycles ($n$) after which
automation saves more effort than manual testing.

**1. Manual testing effort for $n$ runs:**

.. math::

   E_{\text{manual}}(n) = n \times t_{\text{manual}}

where $t_{\text{manual}}$ is the human execution time per test run.

**2. Automated testing effort for $n$ runs:**

.. math::

   E_{\text{auto}}(n) = T_{\text{initial}} + n \times (t_{\text{run}} + t_{\text{maint}})

where $T_{\text{initial}}$ is the initial scripting and setup effort, $t_{\text{run}}$
is the machine execution time per run, and $t_{\text{maint}}$ is the allocated
script maintenance effort per run.

**3. Break-even execution count ($n_{\text{break-even}}$):**

Setting $E_{\text{manual}}(n) = E_{\text{auto}}(n)$ yields:

.. math::

   n \times t_{\text{manual}} = T_{\text{initial}} + n \times (t_{\text{run}} + t_{\text{maint}})

.. math::

   n_{\text{break-even}} = \frac{T_{\text{initial}}}{t_{\text{manual}} - (t_{\text{run}} + t_{\text{maint}})}

**4. Effort saved over $N$ runs:**

.. math::

   \text{Effort Saved} = E_{\text{manual}}(N) - E_{\text{auto}}(N)

.. admonition:: Worked example 1 — laundry service charge automation

   A stable unit test for ``charge(kg)`` takes **16 minutes** manually.
   Automating the test requires **140 minutes** initially, plus **2 minutes**
   per run for execution and script maintenance. The test will run **20 times**.

   **Effort equations:**

   - $E_{\text{manual}}(n) = 16n$
   - $E_{\text{auto}}(n) = 140 + 2n$

   **Break-even calculation:**

   .. math::

      16n = 140 + 2n \implies 14n = 140 \implies n = 10 \text{ runs}

   - At $n = 10$ runs, both methods require exactly $160$ minutes.
   - For $N = 20$ runs:
     - Manual effort: $20 \times 16 = 320$ minutes.
     - Automated effort: $140 + (20 \times 2) = 180$ minutes.
     - Net effort saved: $320 - 180 = 140$ minutes (**43.75% effort reduction**).

.. admonition:: Worked example 2 — e-commerce checkout regression test

   A critical checkout regression test takes **25 minutes** manually.
   Automating the workflow takes **180 minutes** initially and **5 minutes**
   per run including maintenance. The suite will run **15 times**.

   **Break-even calculation:**

   .. math::

      n_{\text{break-even}} = \frac{180}{25 - 5} = \frac{180}{20} = 9 \text{ runs}

   - For $N = 15$ runs:
     - Manual effort: $15 \times 25 = 375$ minutes.
     - Automated effort: $180 + (15 \times 5) = 255$ minutes.
     - Net effort saved: $375 - 255 = 120$ minutes.

If a test will execute fewer times than its break-even point (or if the feature
changes so frequently that maintenance exceeds $t_{\text{manual}}$), manual
testing remains the more economical approach.

Build Reliable Automated Checks
-------------------------------

An automated check should prepare its own starting state, perform a clear
action and assert an observable result. An **assertion** is a check that the
observed value or state matches an expected condition. Keep checks independent
so one failure does not cause unrelated tests to fail.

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

These checks commonly run as part of a continuous integration and delivery
pipeline. See :doc:`CI/CD and GitOps <../devops/delivery/cicd>` for the
canonical pipeline guidance.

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
