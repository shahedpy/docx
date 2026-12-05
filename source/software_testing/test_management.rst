.. _test-management:

Test Management and Process
============================

Test management covers the planning, monitoring, measurement and process
framework that turn individual tests into evidence for release decisions.

Start with :doc:`testing_fundamentals` for test cases, selection techniques
and expected outcomes.

.. _software-testing-process-model:
.. _software-testing-life-cycle:

Software Testing Life Cycle (STLC)
----------------------------------

The **Software Testing Life Cycle (STLC)** organizes the work of designing,
running, and reporting tests. It runs alongside the
:ref:`software-development-life-cycle`. Teams can review requirements early,
prepare tests and environments while code is being built, and use the
results to make release decisions. The activities can overlap or repeat
within an iteration. Monitoring and control run throughout the cycle to
adjust priorities when requirements, progress, or risks change.

.. figure:: assets/software-testing-life-cycle.svg
   :alt: Development supplies acceptance criteria for test planning and design details for test preparation. Test execution and closure supply coverage and remaining risks for the release review.
   :align: center
   :width: 100%
   :class: topic-infographic

   Testing starts with requirements and design. The results inform the release decision.

Test Activities and Deliverables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Requirement analysis.** Identify testable conditions and clarify
   ambiguous expectations. For an Add to Cart feature, define valid
   quantities, the stock limit, and how the total changes when a shopper
   adds or removes an item. Record conditions against their requirements.
2. **Test planning.** Choose coverage, owners, tools, and entry and exit
   criteria. For the cart, automate repeatable price and quantity checks
   and use manual exploration for unfamiliar interactions. A deployed
   build and seeded products are entry criteria. Passing critical cart
   checks and resolving blocking defects are exit criteria.
3. **Test case development.** Turn each priority condition into a case with
   known data and an expected result. With an empty cart and an in-stock
   jacket priced at $80, sign in, search for the jacket, and select **Add
   to Cart**. Expect one unit at $80 and an $80 subtotal before tax and
   shipping. Link that case to the cart requirement.
4. **Environment setup.** Prepare the test server, database fixtures, and
   browser configuration. Seed the jacket and a test account, then run a
   smoke check and confirm that the cart can be reset between runs. Record
   the build and data versions so others can reproduce the results.
5. **Test execution.** Run the cases and record actual results. If the
   cart shows a wrong subtotal, file a defect with the expected amount,
   observed amount, build, and inputs. After a fix, rerun the failing case
   and related price and quantity checks.
6. **Test cycle closure.** Compare the results with the exit criteria and
   publish a :doc:`release test report <release_testing>` with coverage,
   passed, failed, blocked, and unrun cases, open defects, and remaining
   risks. Carry unresolved work and reusable tests into the next cycle.

If testing started before scope and criteria were agreed, map the existing
results to the critical requirements and record any gaps before using those
results to make a release decision.

Development and Testing Responsibilities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: SDLC and STLC scope
   :class: wrapped-table
   :header-rows: 1
   :widths: 18 41 41

   * - Aspect
     - SDLC
     - STLC
   * - Scope
     - Define, build, deliver, and maintain the software.
     - Plan and assess its behavior against requirements and product risks.
   * - Participants
     - Product owners, business analysts, engineers, QA, and operations.
     - Testers coordinate coverage with developers, product specialists,
       and other stakeholders.
   * - Timing
     - Starts with the business need and continues through operation.
     - Starts during requirements work and repeats for changes and releases.
   * - Outcome
     - Working software and an operational plan for supporting it.
     - Evidence of observed behavior, coverage, defects, and remaining risk.

Fund Transfer Release Scenario
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A team agrees that 95% of eligible transfers should receive a final
confirmation within 10 seconds of submitting a valid one-time password
(OTP) under the agreed test workload. It also specifies that the code
expires 60 seconds after issuance. Development designs the transfer API
and OTP verification, then implements both and supplies a release candidate.

Testing turns each requirement into observable checks in an isolated
environment with synthetic accounts. It measures latency from OTP
submission to final confirmation for eligible transfers under load. It
also checks the expiration boundary with a controlled clock and verifies
that incorrect and expired codes return a rejection with no debit or
transfer recorded. The results and any unverified risks go to the release
owner, who decides whether the candidate meets the agreed release criteria.

Test Planning and Design
-------------------------

A **test plan** defines the scope, approach, resources, schedule and control
of testing. **Test design** converts test conditions into executable test
cases.

- Planning answers what, why, when, who and under which constraints.
- Design identifies coverage targets, data, expected results and
  traceability.

.. list-table:: Core contents of a test plan
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 50

   * - Plan element
     - Decision
   * - Scope and objectives
     - Features, exclusions and quality risks
   * - Test basis
     - Versioned requirements, business rules, designs and change history
   * - Approach and levels
     - Techniques, environments and sequence
   * - Environment and data
     - Platforms, dependencies, tools, accounts and prepared records
   * - Schedule and roles
     - Activities, owners, availability and milestones
   * - Control
     - Entry criteria, exit criteria, metrics and reporting
   * - Defect and reporting process
     - Evidence, triage, escalation and decision ownership
   * - Risks and contingencies
     - Threats to testing and fallback arrangements

Test Design Workflow
~~~~~~~~~~~~~~~~~~~~

The process from requirements to executable test cases follows these steps:

1. **Analyze basis** — requirements, risks, architecture and defect history
   provide the test basis.
2. **Identify conditions** — determine what must be checked.
3. **Design cases** — create specific tests with inputs and expected results.
4. **Define oracle** — establish how correctness will be judged before
   executing the case.
5. **Prepare data** — assemble realistic, repeatable test data.

Factors Affecting Test Design
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Adapt design to the product and constraints
   :class: wrapped-table
   :header-rows: 1
   :widths: 28 72

   * - Factor
     - Design response
   * - Risk and impact
     - Exercise likely, high-impact failures early and with more variations.
   * - Requirement quality
     - Resolve ambiguity, conflicting rules and missing observation points.
   * - System complexity
     - Cover interfaces, state transitions and interaction failures.
   * - Time and resources
     - Protect critical coverage and report what could not be tested.
   * - User profile
     - Include relevant roles, skills, permissions and realistic tasks.
   * - Environment
     - Select supported platforms and dependency configurations that affect
       behavior.

Risk-based priority considers both likelihood and impact. Duplicate salary
payments warrant deeper testing than a spelling error. Reassess priorities
when changes or new defects alter the risk; test counts alone do not show
that the important paths are covered.

Identify requirements in specifications, user stories and business rules;
ask the responsible stakeholder to resolve missing actors, boundaries or
conflicting rules. Give each obligation an ID. Use the canonical
:doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>` guide
for testability and traceability, then apply
:ref:`requirements-based-testing` to derive cases.

.. list-table:: Testability review
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 75

   * - Problem
     - Tester response
   * - Vague term
     - Request a measurable value (e.g., replace "search is fast" with "p95 search time stays below 2s at 400 users").
   * - Missing actor
     - Identify the authorized user role or permission level required for the action.
   * - No boundary defined
     - Define valid, invalid and edge limits for numeric and string inputs.
   * - Conflicting rules
     - Resolve the single authoritative source of truth with the product owner.
   * - Unobservable result
     - Require an observable user output, persistent log entry or database change.

.. _test-case-lifecycle:

Test Case Lifecycle
~~~~~~~~~~~~~~~~~~~

1. **Analyze requirements and risks.** Identify normal, alternative and
   exceptional scenarios and link them to their source.
2. **Design and review.** Define data, steps and observable expected results;
   remove duplicate cases that add no distinct coverage.
3. **Prepare.** Set up accounts, data and a known environment baseline.
4. **Execute and record.** Preserve the build, actual result, status and
   evidence for each run.
5. **Report defects.** Link mismatches to reproducible steps, impact and the
   affected case. Distinguish product defects from invalid test setup.
6. **Retest and run regression checks.** Confirm fixes and check their side
   effects; see :ref:`regression-testing`.
7. **Report and maintain.** Summarize coverage and residual risk. Update
   cases after requirement changes, preserve historical results and retire
   obsolete cases with a reason.

.. list-table:: Test case lifecycle activities
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 70

   * - Stage
     - Main activity
   * - Requirement analysis
     - Understand what needs testing, identify constraints and review testability
   * - Scenario identification
     - List normal, alternative, and high-risk exception situations
   * - Test case design
     - Specify preconditions, inputs, actions, and expected results with unique IDs
   * - Data preparation
     - Create valid, boundary, invalid and isolated test datasets
   * - Execution
     - Run the test against an identified build, record actual outcomes and gather evidence
   * - Defect reporting
     - Log mismatches with reproducible steps, logs, screenshots and impact level
   * - Retest and regression
     - Confirm defect fixes and run regression tests to verify that changes caused no side effects
   * - Result reporting
     - Summarize status, execution coverage, open risks and readiness recommendations

.. _defect-lifecycle:

Defect Reporting, Triage and Lifecycle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Record a reproducible mismatch between expected and observed behavior, then
triage it before assigning work. A defect record should identify the affected
build and environment, steps and data, expected and actual results, evidence,
affected requirements or tests, and user or operational impact.

Teams use different workflow states, but a common path is:

1. **New or open** — record the finding and evidence.
2. **Triaged and assigned** — confirm it is reproducible and valid, record a
   duplicate or rejection reason when applicable, assess impact and urgency,
   and assign an owner.
3. **In progress** — investigate and implement a correction or document a
   reason to defer or reject the finding.
4. **Fixed** — identify the candidate build containing the change.
5. **Retest** — rerun the failing case to confirm the original problem is
   resolved; see :ref:`regression-testing` for checks of side effects.
6. **Closed or reopened** — close when verification passes; reopen or return
   it to an active state when the defect remains.

Status names and transitions vary by team. Define them in the project workflow
and retain the decision history. A deferred defect or known issue is a tracked
risk with an owner and disposition, not a verified fix.

**Severity** describes the impact of the defect if it occurs. **Priority**
describes how urgently the team should address it. They are related inputs to
triage, but one does not mechanically determine the other.

.. list-table:: Defect severity and priority
   :class: wrapped-table
   :header-rows: 1
   :widths: 22 39 39

   * - Attribute
     - Question
     - Example
   * - Severity
     - How serious is the product impact?
     - A defect that corrupts stored transactions has high impact.
   * - Priority
     - How soon must the team act, given release timing and business risk?
     - A low-impact wording defect may be scheduled before a public launch.

.. _test-environment:

Control the Test Environment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A test environment includes hardware, software, network, data, tools and
configuration. Record enough detail to reproduce a run:

- Release build, operating system, runtime and dependency versions.
- Server resources, topology, network conditions and feature settings.
- Database schema and dataset version, accounts and permissions.
- Connected services, sandbox endpoints and any stubs or simulators.
- Test-tool versions, reset procedure and differences from production.

Match production where a difference could change the result. If a case
passes on a laptop but fails on a shared server, compare these baselines
before blaming the application. Control shared access and reset state
between runs; keep sensitive data and credentials out of reports.

.. list-table:: Environment baseline and release records
   :class: wrapped-table
   :header-rows: 1
   :widths: 28 72

   * - Record type
     - Required contents for repeatable evidence
   * - Environment baseline
     - Build ID; operating system; server and database versions; configuration
       flags; connected external services; network topology; test tool versions.
   * - Controlled test data
     - Versioned synthetic records (users, permissions, transaction states);
       database snapshot identifier; documented reset procedure before repeated runs.
   * - Release test report
     - Candidate release identity; tested requirements and scenarios; breakdown of
       pass/fail/blocked/not-run results; linked defects; environment deviations;
       residual risks and formal release recommendation.

Monitoring and Measuring Execution
------------------------------------

Monitoring compares actual test progress with the plan. Measurement converts
execution and defect data into evidence for corrective decisions.

- Track status by build, feature, risk and severity.
- Interpret metrics together because one percentage can hide important risk.

.. _test-result-statuses:

Test Result Statuses
~~~~~~~~~~~~~~~~~~~~

.. list-table:: Keep outcomes and missing evidence distinct
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 80

   * - Status
     - Meaning
   * - Pass
     - Observed behavior matches the expected result.
   * - Fail
     - Observed behavior differs from the expected result.
   * - Blocked
     - A dependency, access problem or prerequisite prevents completion.
   * - Not run
     - Execution has not started.
   * - Invalid
     - Incorrect setup or a defective test makes the result unusable.

.. admonition:: Worked example — assigning test result statuses

   A language-learning mobile application undergoes pre-release testing.
   Consider the following five test executions:

   .. list-table:: Case status assignments
      :class: wrapped-table
      :header-rows: 1
      :widths: 15 18 67

      * - Case ID
        - Status
        - Operational Reason
      * - Case A
        - **Pass**
        - Actual lesson completion score matches the expected score exactly.
      * - Case B
        - **Fail**
        - Actual lesson score differs from the approved expected score.
      * - Case C
        - **Blocked**
        - The third-party speech recognition service is offline; execution cannot proceed.
      * - Case D
        - **Not run**
        - Test case is scheduled for the cycle, but execution has not yet started.
      * - Case E
        - **Invalid**
        - Tester used invalid student profile data, rendering the result invalid; test data must be corrected and rerun.

Record the actual output, evidence, build, environment and execution time.
Keep blocked and invalid cases visible; neither establishes a product pass
or failure. Preserve previous runs when a case is repeated.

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

Define status accounting before using these formulas. The examples below
count attempted cases, including blocked attempts, as ``Executed``. Thus
``Remaining`` means not yet attempted; blocked cases still need completion.
If a dashboard counts only completed pass/fail cases as executed, use that
denominator consistently and label the difference. A zero denominator gives
an undefined rate, not a passing result.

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

.. admonition:: Practical example — university fee-payment system metrics

   A fee-payment system has **120 test cases planned**. The team executes
   **90 tests**: **72 pass** and **18 fail**. The cycle logs **24 defects**,
   of which **18 are fixed**. The fee calculation rules recently changed.

   .. math::

      \text{Execution rate} = \frac{90}{120} \times 100 = 75.0\%

   .. math::

      \text{Pass rate} = \frac{72}{90} \times 100 = 80.0\%

   .. math::

      \text{Failure rate} = \frac{18}{90} \times 100 = 20.0\%

   .. math::

      \text{Remaining tests} = 120 - 90 = 30 \text{ unexecuted tests}

   .. math::

      \text{Defect closure rate} = \frac{18}{24} \times 100 = 75.0\%

   **Release readiness analysis:**
   These percentages alone do not establish release readiness. 25% of planned
   tests remain unexecuted (30 tests), 20% of executed tests failed, and 6
   reported defects remain open. Furthermore, because fee calculation rules
   recently changed, targeted regression tests must be executed before
   recommending release.

Test Design Effectiveness
~~~~~~~~~~~~~~~~~~~~~~~~~

Review distinct defects found, their severity, requirement coverage,
duplicates and effort. More cases do not necessarily detect more important
faults. One explicitly scoped measure is:

.. math::

   \text{DDE} = \frac{D_{\text{set}}}{D_{\text{set}} + D_{\text{later}}} \times 100\%

Here, ``D_set`` counts distinct defects found by the designed test suite and
``D_later`` counts additional distinct defects found later within the same scope
and cutoff (such as during user acceptance testing).

An **escaped defect** (also called a defect escape or leakage in some teams)
is found after the test phase or release that was expected to detect it. When
reporting an escape rate, state the cutoff, scope and denominator: teams may
count escapes between test levels or only defects found after release. Such a
measure helps identify gaps in requirements, test design or environments; it
does not estimate defects that remain undiscovered.

.. admonition:: Worked example — pre-release defect detection effectiveness

   A language-learning application has **70 designed test cases**.
   The designed test suite discovers **45 distinct defects**.
   Later user testing discovers **15 additional distinct defects** within the
   same functional scope before release.

   .. math::

      \text{DDE} = \frac{45}{45 + 15} \times 100 = \frac{45}{60} \times 100 = 75.0\%

   **Operational meaning:**
   The formal test suite detected 75% of all distinct defects that were
   discovered before release in this scope. Note that the 70 designed test
   cases are *not* part of the denominator.

   **Limitations of the metric:**

   1. It is purely retrospective and dependent on subsequent defect discovery.
   2. It reveals nothing about unknown, latent defects that remain undiscovered.
   3. It treats all defects equally, ignoring defect severity and business impact.
   4. It does not measure the effort or cost required to design and execute tests.

   **Actionable lifecycle improvements after escaped defects:**

   - Trace every escaped defect to requirements to identify missing test scenarios.
   - Add targeted boundary, concurrency and error-handling test cases.
   - Remove redundant duplicate test cases that add execution cost without unique coverage.
   - Update regression suites and record exact environment baselines.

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

   C_{\text{auto}} = I + n(r + m)

Here, ``I`` is initial scripting time, ``n`` is the number of executions,
``r`` is run time and ``m`` is maintenance time allocated per run.

**Example:** If a manual test takes 20 minutes, automation takes 180 minutes
to create, and each automated run plus its allocated maintenance costs
2 minutes, the costs are equal at 10 runs:

.. math::

   20n = 180 + 2n \implies 18n = 180 \implies n = 10

Beyond 10 executions, automated testing becomes cheaper under these
assumptions. Account for changing maintenance effort and infrastructure
costs when applying the model to a real project.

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
- :doc:`user_acceptance_testing` — user and business acceptance evidence.

Related Topics
--------------

- :doc:`testing_fundamentals` — test case components and selection
  approaches.
- :doc:`release_testing` — applying metrics to release decisions.
- :doc:`test_automation` — implementing automated testing.

References
----------

- `ISTQB test activities and tasks, section 1.4.1 <https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=18>`__
