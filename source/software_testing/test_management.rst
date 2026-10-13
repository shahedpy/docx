.. _test-management:

Test Management and Process
============================

Test management covers the planning, monitoring, measurement and process
framework that turn individual tests into evidence for release decisions.

Test Planning and Design
-------------------------

A **test plan** defines the scope, approach, resources, schedule and control
of testing. **Test design** converts test conditions into executable test
cases.

- Planning answers what, why, when, who and under which constraints.
- Design identifies coverage targets, data, expected results and
  traceability.

.. list-table:: Core contents of a test plan
   :header-rows: 1
   :widths: 30 50

   * - Plan element
     - Decision
   * - Scope and objectives
     - Features, exclusions and quality risks
   * - Approach and levels
     - Techniques, environments and sequence
   * - Control
     - Entry criteria, exit criteria, metrics and reporting

Test Design Workflow
~~~~~~~~~~~~~~~~~~~~

The process from requirements to executable test cases follows these steps:

1. **Analyze basis** — requirements, risks, architecture and defect history
   provide the test basis.
2. **Identify conditions** — determine what must be checked.
3. **Design cases** — create specific tests with inputs and expected results.
4. **Prepare data** — assemble realistic test data.
5. **Define oracle** — establish how correctness will be judged.

Monitoring and Measuring Execution
------------------------------------

Monitoring compares actual test progress with the plan. Measurement converts
execution and defect data into evidence for corrective decisions.

- Track status by build, feature, risk and severity.
- Interpret metrics together because one percentage can hide important risk.

.. _test-execution-metrics:

Execution Metrics and Formulas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Test execution metrics
   :header-rows: 1
   :widths: 25 45

   * - Metric
     - Formula
   * - Execution rate
     - Executed ÷ Total × 100
   * - Pass rate
     - Passed ÷ Executed × 100
   * - Failure rate
     - Failed ÷ Executed × 100
   * - Blocked rate
     - Blocked ÷ Total × 100
   * - Remaining tests
     - Total − Executed
   * - Defect closure rate
     - Fixed defects ÷ Reported defects × 100

.. admonition:: Worked example — metric analysis

   A test cycle contains 150 cases. The team executed 120: 84 passed, 24
   failed and 12 blocked. It reported 30 defects and fixed 18.

   **Calculations:**

   .. math::

      \text{Execution rate} = \frac{120}{150} \times 100 = 80\%

   .. math::

      \text{Pass rate} = \frac{84}{120} \times 100 = 70\%

   .. math::

      \text{Failure rate} = \frac{24}{120} \times 100 = 20\%

   .. math::

      \text{Blocked rate} = \frac{12}{150} \times 100 = 8\%

   .. math::

      \text{Remaining tests} = 150 - 120 = 30

   .. math::

      \text{Defect closure rate} = \frac{18}{30} \times 100 = 60\%

   **Interpretation:** The software is not ready for release. Only 80% of
   tests have been executed, 20% of executed tests failed, 8% of all tests
   are blocked, and 40% of reported defects remain open. More testing and
   defect resolution are required before release.

Interpreting Test Metrics
~~~~~~~~~~~~~~~~~~~~~~~~~~

Metrics support decisions only when the denominator, status rules, severity
and product risk remain clear.

- A high pass rate can coexist with unexecuted critical tests.
- A high closure rate can hide reopened or poorly fixed defects.
- Trend and risk matter more than an isolated percentage.

.. _fee-payment-metrics-example:

.. admonition:: Practical example — university fee-payment system metrics

   A fee-payment system has 200 test cases planned. In sprint 3, the team
   executed 160 cases: 120 passed, 32 failed, and 8 were blocked. 40 defects
   were reported and 28 were fixed.

   .. code-block:: python

      total = 200
      executed = 160
      passed = 120
      failed = 32
      blocked = 8
      reported_defects = 40
      fixed_defects = 28

      execution_rate = (executed / total) * 100          # 80.0%
      pass_rate = (passed / executed) * 100              # 75.0%
      failure_rate = (failed / executed) * 100           # 20.0%
      blocked_rate = (blocked / total) * 100             # 4.0%
      remaining = total - executed                       # 40
      defect_closure = (fixed_defects / reported_defects) * 100  # 70.0%

      print(f"Execution rate:      {execution_rate:.1f}%")
      print(f"Pass rate:           {pass_rate:.1f}%")
      print(f"Failure rate:        {failure_rate:.1f}%")
      print(f"Blocked rate:        {blocked_rate:.1f}%")
      print(f"Remaining tests:     {remaining}")
      print(f"Defect closure rate: {defect_closure:.1f}%")

   With 40 tests remaining, 20% failures and 30% of defects still open,
   release is premature without further testing and defect resolution.

Manual and Automated Testing
------------------------------

.. list-table:: Manual and automated testing compared
   :header-rows: 1
   :widths: 35 35

   * - Manual testing
     - Automated testing
   * - Human-executed testing
     - Tool- or script-executed testing
   * - Exploration and investigation
     - Repeated stable checks
   * - Usability and visual judgement
     - Data-driven validation
   * - Unstable or rapidly changing features
     - Regression and build verification

Automation Selection
~~~~~~~~~~~~~~~~~~~~~

Automation gives value when a test is repeatable, stable, important and has a
clear machine-checkable expected result.

- Automation shifts effort toward script design, maintenance and environment
  control.
- Poor candidates create fragile scripts and false confidence.

Automation Cost Analysis
~~~~~~~~~~~~~~~~~~~~~~~~~

A simple break-even model compares repeated manual effort with automation
development and maintenance.

The break-even point is the number of test executions after which automation
becomes more cost-effective than manual testing.

.. math::

   \text{Manual cost} = n \times \text{manual time per execution}

.. math::

   \text{Automation cost} = \text{initial scripting time} + n \times \text{automated run time}

**Example:** If a manual test takes 20 minutes, automation takes 180 minutes
to create, and each automated run costs 2 minutes, break-even occurs after
10 runs:

.. math::

   20n = 180 + 2n \implies 18n = 180 \implies n = 10

After 10 executions, automated testing becomes cheaper.

Test Team Organization
-----------------------

.. list-table:: Test team structures
   :header-rows: 1
   :widths: 25 50

   * - Structure
     - Main characteristic
   * - Developer-led
     - Fast feedback, but less independence
   * - Independent test team
     - Stronger objectivity and specialist focus
   * - Embedded or hybrid
     - Testers work with teams while retaining quality oversight

.. _test-oracles:

Test Oracles
-------------

A test oracle is the mechanism or source used to decide whether an observed
result is correct. An oracle must define more than visible output when state,
logs, messages or side effects matter. Weak or ambiguous requirements create
an oracle problem.

.. list-table:: Types of test oracle
   :header-rows: 1
   :widths: 25 50

   * - Oracle source
     - Example
   * - Specification or rule
     - Approved grading or fee policy
   * - Reference implementation
     - Compare with a trusted older system
   * - Invariant or relation
     - Balance must remain conserved; sorting twice gives the same result

.. admonition:: Worked example — oracle selection

   A route-planning feature returns a path that appears reasonable, but
   several different paths may all be valid. The requirement says only
   "find a good route."

   ====================  =============================================
   Problem               Analysis
   ====================  =============================================
   Exact comparison      Several outputs can be correct, so one fixed
                         expected path is too strict.
   Property oracle       The path must connect start to destination,
                         use valid roads and stay within a defined cost
                         limit.
   Requirement issue     "Good route" lacks a measurable acceptance
                         rule.
   ====================  =============================================

Software Testing Process Model
-------------------------------

A testing process model organizes testing as connected activities with
inputs, outputs, controls and feedback rather than as isolated test
execution. The model connects planning with design, implementation,
execution and completion. Monitoring and control operate throughout the
process.

**Four process activities:**

1. **Test planning and control** — establishes objectives, scope, risks,
   strategy, resources, schedule and completion criteria. Control compares
   actual progress with the plan and initiates corrective action.

2. **Test analysis and design** — analysis identifies what must be tested.
   Design determines how to test it and what coverage evidence is required.
   Derive conditions from requirements, architecture, risks and usage.

3. **Implementation and execution** — organizes cases into procedures and
   suites, prepares data and environments, builds automation, runs tests
   and records evidence. Compare actual results with the oracle. Report
   defects, retest fixes and run regression tests.

4. **Evaluating exit criteria and reporting** — evaluates coverage,
   unresolved defects, residual risk and completion criteria before
   reporting readiness. Completion reports explain what was tested and what
   remains uncertain. Lessons and reusable assets feed the next cycle.

.. admonition:: Worked example — process model

   A team starts executing available tests without approved scope, risk
   priorities or exit criteria. Halfway through, management asks whether the
   release is ready.

   ==================  ================================================
   Issue               Analysis
   ==================  ================================================
   Skipped work        Planning, risk analysis, traceability and
                       completion criteria were not established.
   Missing evidence    Coverage against critical requirements and
                       residual risk cannot be judged.
   Correction          Define risk-based scope and exit criteria, then
                       map current results to them.
   ==================  ================================================

Three Major Test Levels
------------------------

.. list-table:: Development, release and user testing
   :header-rows: 1
   :widths: 18 38 25

   * - Level
     - Main purpose
     - Typical performer
   * - Development testing
     - Find defects while building software
     - Developers and development testers
   * - Release testing
     - Assess a complete release independently
     - Separate test or QA team
   * - User testing
     - Judge fitness for real operational use
     - Customers, users or representatives

Responsibility, independence, environment and purpose change across these
three stages. For detailed coverage of each level:

- :doc:`unit_and_component_testing` — development-level testing.
- :doc:`system_testing` — system-level evaluation.
- :doc:`release_testing` — release-level evidence and decisions.

Related Topics
--------------

- :doc:`testing_fundamentals` — test case components and selection
  approaches.
- :doc:`release_testing` — applying metrics to release decisions.
- :doc:`test_automation` — implementing automated testing.
