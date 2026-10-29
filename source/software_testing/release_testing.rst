.. _release-testing:

Release Testing
===============

Release testing evaluates a complete release candidate against its agreed
requirements and release risks. It provides evidence for a release decision;
it does not guarantee that the product is defect-free.

Read :doc:`testing_fundamentals`, :doc:`test_management` and
:doc:`system_testing` first. Development testing provides feedback while
building components; release testing assesses the identified complete
candidate, often with a team independent of its developers.

.. list-table:: Development and release testing compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 40 40

   * - Area
     - Development testing
     - Release testing
   * - Purpose
     - Find defects while building software
     - Judge delivery and release readiness
   * - Target object
     - Unit, component or intermediate integration
     - Complete, identified release candidate
   * - Performer
     - Developers and development testers
     - Separate QA or independent test team
   * - Main result
     - Fast feedback for code correction
     - Evidence and release recommendation

Prepare a Release Test Cycle
----------------------------

Before execution, identify the candidate build and define the scope. Use the
approved requirements, user workflows, defect history and change list to
choose what needs testing.

.. list-table:: Release-test basis
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 70

   * - Source
     - What the tester uses it for
   * - Requirements
     - Expected functions, valid ranges and system limits
   * - Business rules
     - Correct decision tables, formulas and calculations
   * - Use cases
     - User goals, main flows and alternative paths
   * - Operational profile
     - Realistic feature frequency and concurrent usage mix
   * - Service targets
     - Response time, capacity, error rate and availability limits

1. Record the candidate version, deployment package and configuration.
2. Trace important requirements and changes to planned tests.
3. Prioritize critical user scenarios, integrations and high-risk changes.
4. Prepare a production-like environment, representative data and supported
   configuration matrix.
5. Agree on entry criteria, exit criteria and who can accept residual risk.
6. Preserve test results, defects and environment details with the candidate.

The test scope should account for the changes in the candidate and the paths
that those changes could affect. Include regression coverage for important
existing behavior, not only the new feature.

Evaluate the Candidate
----------------------

Select activities that match the product and the release risk. A release cycle
may include:

- **Requirements-based testing** to check that the specified behavior is
  present and correct.
- **Scenario testing** to exercise complete tasks in realistic sequences.
- **Regression testing** to detect unintended changes to established
  behavior.
- **Compatibility testing** across supported platforms, browsers, devices or
  integrations.
- **Installation and upgrade testing** to check fresh installs, migrations,
  rollback procedures and retained data where applicable.
- **Performance and reliability checks** against stated service targets and
  operating conditions.
- **Exploratory testing** to dynamically design and perform checks based on
  tester knowledge, observations and earlier results, especially in risky
  areas that scripted cases may not cover.
- **Ad-hoc testing** for informal checks performed without test analysis and
  test design. It can expose unexpected behavior, but record enough context
  to reproduce useful findings. Ad-hoc and exploratory testing can overlap;
  exploratory work is guided by learning and adapts as evidence emerges.
- **Security testing** to assess security requirements, controls and attack
  paths. See :doc:`DevSecOps and Software Supply Chain Security
  <../devops/security>` and :doc:`Vulnerability Assessment and Penetration
  Testing <../devops/vapt>` for the canonical security guidance.
- :doc:`user_acceptance_testing` when designated users or representatives
  must assess fitness for their work.

Alpha and beta programs can collect feedback from selected or broader user
groups. They complement controlled release testing; participation alone does
not show that defined requirements or release criteria have passed.

.. _requirements-based-testing:

Requirements-Based Testing
--------------------------

Derive tests from each required rule and observable result. Use the
:doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>` guide
for writing testable requirements and maintaining a requirements traceability
matrix (RTM). Release testing adds candidate-specific results and defects
to that traceability.

1. Identify the requirement, actor, trigger, data limits and error behavior.
2. Resolve vague terms or conflicting rules with the requirement owner
   before deciding the expected result.
3. Select positive, negative, boundary and alternative-path cases using
   :doc:`testing_fundamentals`.
4. Define visible output and stored side effects, including permissions,
   balances, audit records and notifications where applicable.
5. Link cases to requirement IDs, execute against the candidate and retain
   results and defects. Trace forward to find coverage gaps and backward
   to explain why each case exists.

.. list-table:: Weak vs testable requirements
   :class: wrapped-table
   :header-rows: 1
   :widths: 35 65

   * - Weak wording
     - Testable wording
   * - The page loads quickly
     - p95 response time remains below 2.0 seconds at 500 concurrent users.
   * - Invalid IDs are rejected
     - IDs other than eight digits show error message E17 and prevent submission.
   * - Managers can get reports
     - An authorized manager downloads a monthly PDF for a selected month within 3 seconds.

.. list-table:: Requirement traceability matrix (RTM)
   :class: wrapped-table
   :header-rows: 1
   :widths: 35 35 30

   * - Requirement
     - Tests
     - Result
   * - R1: Valid login
     - TC-01 and TC-02
     - Pass
   * - R2: Lock account after five failed attempts
     - TC-03 and TC-04
     - One failure (defect D-44 logged)
   * - R3: Password reset via email
     - TC-05 and TC-06
     - Pass

.. list-table:: Requirement test case categories
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 30 50

   * - Case category
     - Purpose
     - Example
   * - Positive
     - Confirm valid expected behavior
     - Valid eight-digit ID accepted and logged
   * - Negative
     - Confirm invalid input rejection
     - Letter in numeric ID rejected with error E17
   * - Boundary
     - Check limits and transition edges
     - Seven, eight and nine digits tested
   * - Alternative
     - Check another permitted path
     - Password reset through verified recovery email

**Example:** A transfer rule permits Tk 100 through Tk 50,000 per transaction
and at most Tk 100,000 per day. Test 99, 100, 50,000 and 50,001 against the
transaction limits. With Tk 80,000 already transferred, test a new transfer
of 20,000 and, in a separately reset case, 20,001. A success must update both
balances once, store the transaction and show a unique confirmation number;
a rejected transfer must not change balances.

Requirements Coverage
~~~~~~~~~~~~~~~~~~~~~

Define what counts as covered before reporting a percentage. One execution
measure is:

.. math::

   C = \frac{R_{\text{executed}}}{R_{\text{total}}} \times 100\%

Here, ``R_executed`` counts testable requirements with a recorded test result
and ``R_total`` counts all testable requirements in scope.

If 34 of 40 requirements have at least one completed test with a recorded
result, this measure is ``34 / 40 × 100 = 85%``. It is not an 85% pass rate,
and one executed case may leave other conditions for that requirement
untested. Report failed, blocked and untested conditions separately, along
with coverage of critical requirements. Use a stricter criterion, such as
all planned conditions executed, when that is the agreed coverage rule.

.. admonition:: Worked example — camping-permit portal requirements coverage and traceability

   A camping-permit portal specifies three core rules:

   - **R1:** Accepts whole-number group sizes from 2 to 8 inclusive.
   - **R2:** Only licensed guides may submit applications.
   - **R3:** An accepted application creates exactly one permit record and one confirmation.

   The release candidate has **25 total testable requirements**. Tests with
   recorded results cover **20 requirements** (including two requirements that
   had failing tests). The remaining **5 requirements** have no executed tests.

   **Requirements coverage calculation:**

   .. math::

      \text{Coverage} = \frac{20}{25} \times 100 = 80.0\%

   **What the 80% measure shows:**
   It shows that 80% of identified testable requirements had at least one test
   case executed against the candidate build.

   **What the 80% measure does NOT show:**

   - It does *not* indicate that 80% of tests passed (two covered requirements
     actually failed).
   - It does *not* prove that the 20 requirements were tested thoroughly across
     all boundary, invalid and error conditions.
   - It does *not* show compliance with performance, concurrency or security standards.
   - Five requirements remain completely unverified, representing unknown release risk.

   .. list-table:: Traceability of test cases to requirements R1–R3
      :class: wrapped-table
      :header-rows: 1
      :widths: 15 28 32 25

      * - Case ID / Link
        - Precondition / Input
        - Expected Result
        - Oracle
      * - C1 / R1–R3
        - Licensed guide; group size 5
        - Application accepted; exactly one permit and confirmation record stored.
        - Normal group range & permit generation rules.
      * - C2 / R1
        - Licensed guide; group size 2
        - Application accepted: lower limit is included.
        - R1 inclusive lower boundary ($2 \le \text{size} \le 8$).
      * - C3 / R1
        - Licensed guide; group size 8
        - Application accepted: upper limit is included.
        - R1 inclusive upper boundary ($2 \le \text{size} \le 8$).
      * - C4 / R1
        - Licensed guide; group size 1
        - Application rejected with clear error message.
        - R1 lower invalid boundary ($< 2$).
      * - C5 / R1
        - Licensed guide; group size 9
        - Application rejected with clear error message.
        - R1 upper invalid boundary ($> 8$).
      * - C6 / R2
        - Unlicensed user; group size 4
        - Application rejected with permission denied error.
        - R2 role access control rule.

.. _scenario-testing:

Scenario and End-to-End Testing
-------------------------------

A scenario follows an actor's realistic task across several features.
End-to-end testing follows the complete business flow through the involved
systems, including external services and asynchronous work needed to reach
the final result.

Define the actor and goal, preconditions, normal successful flow, alternative
valid flow, exception flow and final visible and stored state. Vary user
roles, interruptions, repeated submissions, concurrent actions and unusual
data states. Use correlation IDs to follow a transaction across components.

.. list-table:: Scenario anatomy
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 75

   * - Part
     - What the tester defines
   * - Precondition
     - What state and data must already be true before starting
   * - Main flow
     - The normal successful sequence of actions to achieve the goal
   * - Alternative flow
     - Another valid route to the goal (e.g. approved item replacement)
   * - Exception flow
     - Handling timeouts, rejections, or external interruptions
   * - Postcondition
     - Final visible output, database state, audit records and notifications

.. list-table:: Scenario variations and risks revealed
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 70

   * - Variation
     - Risk revealed
   * - Different user role
     - Unauthorized action permitted or mandatory step skipped
   * - Interrupted step
     - Unsafe state recovery, lost payment or half-committed data
   * - Repeated action
     - Duplicate transaction or double charging (lack of idempotency)
   * - Concurrent action
     - Race conditions, overselling inventory or seat double-booking
   * - Unusual data state
     - Hidden business rule conflicts or unhandled edge cases

**Worked example: the final course seat**

- **Preconditions:** Two eligible students, one available seat and usable
  payment accounts.
- **Normal flow:** Verify eligibility, reserve the seat, confirm payment,
  record enrollment and send confirmation.
- **Concurrent variation:** Submit both requests together. At most one
  student receives the seat; the other gets an accurate outcome.
- **Interrupted variation:** The bank deducts a fee, but the portal times
  out. Check reconciliation, safe retry or refund according to the agreed
  policy, without a second charge.
- **Postconditions:** Seat count, enrollment, payment records and
  notification status agree. A success message alone is insufficient.

For a food-delivery order, an alternative flow might replace an unavailable
item after customer approval. Verify the revised price and item for every
party. If cancellation is chosen, check refund, stock, rider assignment,
notification and audit state rather than only the screen message.

.. _release-performance-evidence:

Release Performance Evidence
----------------------------

Use the :ref:`performance-workload-model` to specify demand and measurement.
Agree on the workload, environment, duration and every pass limit before
execution. For example, at 800 concurrent users for 60 minutes, require p95
below 2.5 seconds and error rate below 1%. Both limits must pass.

.. admonition:: Worked example — throughput passes but the release does not

   A 30-minute run attempts 18,000 requests; 17,640 succeed. The observed p95
   is 2.8 seconds. Limits require at least 9.5 successful requests per second,
   p95 below 2.5 seconds and errors below 1%.

   - Duration: ``30 × 60 = 1,800`` seconds.
   - Successful throughput: ``17,640 / 1,800 = 9.8`` requests per second.
   - Failed requests: ``18,000 - 17,640 = 360``.
   - Error rate: ``360 / 18,000 × 100 = 2%``.

   Throughput passes; latency and errors fail. Hold the candidate under these
   criteria, investigate the failures and repeat the relevant tests after
   correction. Averaging passing and failing measures would conceal risk.

.. admonition:: Worked example — local-news release performance evaluation

   A local-news publishing application expects 900 concurrent readers. Its
   release test runs 60% article reads, 25% searches and 15% comments for
   25 minutes after a 10-minute ramp. Of 30,000 attempted requests, 29,850
   succeeded; observed p95 response time was 2.7 seconds. Database queues grow
   during slow periods. Targets: $\ge 19$ req/s throughput, p95 $< 2.5$s, errors $< 1\%$.

   .. list-table:: Local-news release performance scorecard
      :class: wrapped-table
      :header-rows: 1
      :widths: 22 38 22 18

      * - Measure
        - Calculation / Observation
        - Target SLA
        - Result
      * - Successful throughput
        - $\frac{29,850}{25 \times 60} = \frac{29,850}{1,500} = 19.9\text{ req/s}$
        - $\ge 19\text{ req/s}$
        - **Pass**
      * - Error rate
        - $\frac{30,000 - 29,850}{30,000} \times 100 = \frac{150}{30,000} \times 100 = 0.5\%$
        - $< 1.0\%$
        - **Pass**
      * - 95th percentile latency (p95)
        - $2.7\text{ seconds}$
        - $< 2.5\text{ seconds}$
        - **FAIL**

   **Release recommendation:** **Hold or reject the release candidate.**
   Even though throughput and error rate targets pass, the mandatory p95
   latency target fails. Growing database queues indicate a serious query or
   connection bottleneck that will degrade user experience under peak load.
   Repeat tests only after optimizing slow queries and tuning database connection pools.

Make a Release Decision
-----------------------

.. list-table:: Three release-test approaches compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 35 40

   * - Approach
     - Starts from
     - Main evidence produced
   * - Requirements-based
     - Written rules, criteria and contracts
     - Requirement coverage, verification and functional conformance
   * - Scenario-based
     - User goals and realistic end-to-end flows
     - Multi-feature task completion and correct final system state
   * - Performance-based
     - Stated workload models and service targets
     - Latency percentiles, throughput, error rates and resource evidence

Compare the evidence with the exit criteria agreed before the test cycle. A
release review should consider:

- Results for critical requirements and user workflows.
- Open defects by severity, affected users and available workarounds.
- Completion of required security, compatibility and operational checks.
- Test coverage gaps, blocked tests and limitations in the environment.
- Rollback, monitoring and support readiness where relevant.
- The owner who accepts each unresolved risk.

.. list-table:: Evidence-based release decision questions
   :class: wrapped-table
   :header-rows: 1
   :widths: 35 65

   * - Decision question
     - Evidence required
   * - Did required behavior work?
     - Requirements-based test results, boundary checks and RTM links
   * - Did realistic goals complete?
     - End-to-end scenario results, concurrency checks and final-state audit
   * - Did performance targets pass?
     - p95 latency, throughput, error rate and resource utilization under workload
   * - What remains unknown?
     - Blocked tests, untested features and environment fidelity differences
   * - What risk remains?
     - Defect severity, affected users, data impact and available workarounds

The outcome may be to release, hold the candidate, or release with explicitly
accepted conditions. If a release proceeds with a known defect, the designated
decision owner should record its impact, workaround, rationale and acceptance
of residual risk. This is a release decision about a known issue; it is
different from an escaped defect discovered only after the intended test phase
or release. Record the rationale, evidence, known issues and risk owners so the
decision can be reviewed later.
Do not use a pass percentage by itself as a release gate; a small number of
failed critical cases can outweigh many passing low-risk cases.

.. admonition:: Worked example — governance approval bypass release gate

   A volunteer management system nears scheduled release. System and acceptance
   testing find that the mandatory business governance rule requiring **supervisor
   approval for any volunteer shift exceeding eight hours is bypassed**, allowing
   coordinators to assign 12-hour shifts without authorization.

   - **Verdict:** **Hold or reject release.**
   - **Rationale:** While standard shift assignments pass, bypassing an
     organizational governance control violates safety and legal compliance.
   - **Required action:** Correct the approval workflow in the candidate build,
     verify with an automated regression check, and obtain re-inspection sign-off
     from the operations director before deployment.

.. list-table:: Structure of a release-test report
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 75

   * - Section
     - What the tester records
   * - Release identity
     - Candidate build number, deployment package, commit and environment baseline
   * - Scope
     - Requirements evaluated, scenarios exercised, workload model and exclusions
   * - Results
     - Passed, failed, blocked and untested counts with detailed execution logs
   * - Residual risk
     - Open defects by severity, known workarounds and unverified areas
   * - Recommendation
     - Clear verdict: Accept, Reject/Hold, or Conditional acceptance with named owners

Link supporting records so the decision can be checked independently.

**Integrated example:** A library allows five active loans, sends a due-date
email after checkout and must never lend the same final copy to two users.
Test starting counts of four and five loans: the fifth loan is allowed and
the sixth is rejected. Exercise last-copy concurrency and email failure
after a successful loan; notification retry must preserve the loan and avoid
duplicate sends according to the delivery contract. If two users receive
the last copy and p95 is 4.1 seconds against a 3-second limit, hold the
candidate even when the error-rate target passes. Correct and retest the
failed rules and performance, then run affected regression scenarios.

For execution measures and test-process controls, see
:doc:`test_management`. For whole-system performance, reliability and
recovery evaluation, see :doc:`system_testing`.

Related Topics
--------------

- :doc:`testing_fundamentals` — test cases, expected results and test
  selection.
- :doc:`test_management` — plans, metrics, exit criteria and reporting.
- :doc:`system_testing` — evaluation of the complete integrated product.
- :doc:`user_acceptance_testing` — user workflows, business policies and
  acceptance decisions.
- :doc:`test_automation` — repeatable checks that can run with each candidate.
