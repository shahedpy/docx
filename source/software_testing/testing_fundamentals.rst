.. _testing-fundamentals:

Testing Fundamentals
====================

Software testing checks whether a product behaves as specified and meets its
users' needs. This page covers the terminology, test case design, selection
strategies and the distinction between white-box and black-box testing.

For quality definitions and the five views of quality, see
:doc:`software_quality`.

.. _test-scenarios-and-test-cases:

Test Scenarios and Test Cases
-----------------------------

In common team usage, a **test scenario** describes a behavior or user flow
to examine; it answers **what to test**. A **test case** defines one
repeatable check, including its preconditions, inputs, actions and expected
results; it explains **how to check one condition**. One scenario can be
covered by several test cases.

.. list-table:: Test scenarios and test cases compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 22 39 39

   * - Aspect
     - Test scenario (planning usage)
     - Test case
   * - Focus
     - Behavior or user flow to examine
     - One verifiable outcome
   * - Detail
     - High-level scope; it may leave data and execution steps open
     - Preconditions, inputs, actions and expected results
   * - Relationship
     - Can group several related cases
     - Checks a particular condition within the scenario

**Example — sign-in:** The planning scenario is “Verify sign-in behavior.”
The cases below check different outcomes within that behavior:

.. list-table:: Sign-in test cases
   :class: wrapped-table
   :header-rows: 1
   :widths: 18 42 40

   * - Case
     - Condition and action
     - Expected result
   * - LOGIN-01
     - Submit valid credentials for an active account.
     - The account is authenticated and the dashboard appears.
   * - LOGIN-02
     - Submit an incorrect password for an active account.
     - Access is rejected and no authenticated session is created.
   * - LOGIN-03
     - Submit the form without a password.
     - A required-field message appears and no session is created.

**Terminology varies:** Some formal references, including the ISTQB Standard
Glossary v3.3, use *test scenario* as a synonym for *test procedure
specification*—a document describing an ordered sequence of test actions.
When following that vocabulary, use *test condition* for the high-level
aspect to examine and *test procedure* for the execution sequence. See the
`ISTQB Standard Glossary v3.3
<https://api.glossary.istqb.org/storage/help/R0uz58NqLzUz48LVUuyGSF76NFj4LHQazSs0GlNS.pdf>`_.

Test Cases
----------

A test case is a documented set of conditions, inputs, execution steps and
expected results used to evaluate a specific software behavior. A good test
case can be repeated and independently judged. Expected results must be
defined before observing the actual result.

**Example:** For ``marks = 85``, the expected grade is A+ according to the
approved grading rule.

.. list-table:: Components of a good test case
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 50

   * - Component
     - Purpose
   * - Test case ID
     - Uniquely identifies the test
   * - Objective
     - States the behavior being checked
   * - Preconditions
     - Defines the required starting state
   * - Input and steps
     - Specify data and actions
   * - Expected result
     - Defines correct behavior before execution
   * - Actual result
     - Records observation after execution
   * - Status
     - Outcome using the agreed :ref:`test-result-statuses`
   * - Traceability
     - Requirement or risk that justifies the test
   * - Execution context and evidence
     - Build, environment, data version, logs and observed record identifiers

Test Suites
~~~~~~~~~~~

A **test suite** groups test procedures or scripts selected for a particular
run. A team may organize suites by feature, risk, test level or release gate.
The suite is an execution grouping; the reusable test cases and their results
remain individually identifiable. Keep a shared case definition in one place
and reference it from each suite that needs it. See the `ISTQB definition of
test suite <https://glossary.istqb.org/en_US/term/test-suite>`__.

.. admonition:: Worked example — student result processing

   A university result processing system calculates grades based on marks
   entered by the user.

   .. list-table::
      :header-rows: 1
      :widths: 12 28 15 15 18

      * - Test Case ID
        - Objective
        - Precondition
        - Input Marks
        - Expected Output
      * - TC-01
        - Check excellent grade
        - Logged in
        - 85
        - A+
      * - TC-02
        - Check upper boundary value
        - Logged in
        - 80
        - A+
      * - TC-03
        - Check pass grade
        - Logged in
        - 40
        - D
      * - TC-04
        - Check fail grade
        - Logged in
        - 35
        - F
      * - TC-05
        - Check invalid input
        - Logged in
        - 105
        - Invalid Marks

I/O Test Cases vs. Defect-Focused Tests
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Test cases generally serve one of two complementary purposes:

1. **Input/Output (I/O) test cases** verify that specified functions and state
   transitions behave as intended under expected valid, boundary and rejected
   inputs.
2. **Defect-focused test cases** deliberately target known software failure
   modes, architectural risks, boundary ambiguities, timing windows and
   concurrency hazards.

.. admonition:: Worked example — bicycle rental kiosk

   A bicycle-rental kiosk rents a bicycle only when the customer has an active
   membership and a bicycle is available. Successful rental shows a confirmation,
   marks one bicycle rented, and decrements the available count by 1. Rejected
   requests leave the count unchanged. Two customers may simultaneously request
   the final available bicycle.

   .. list-table:: I/O test cases for bicycle rental kiosk
      :class: wrapped-table
      :header-rows: 1
      :widths: 12 28 25 35

      * - Case ID
        - Precondition
        - Input or Action
        - Expected Output and State
      * - BK-01
        - Active member; 2 bicycles available
        - Request one bicycle
        - Confirmation displayed; rental recorded; available count becomes 1.
      * - BK-02
        - Inactive membership; 2 bicycles available
        - Request one bicycle
        - Rejection message displayed; no rental recorded; available count remains 2.
      * - BK-03
        - Active member; 0 bicycles available
        - Request one bicycle
        - "No bicycles available" displayed; available count remains 0.

   **Defect-focused test (concurrency race condition):**
   Two active members concurrently submit requests for the single remaining
   bicycle (`available = 1`) within the same processing window.
   *Expected outcome:* Exactly one rental succeeds, the available count becomes
   0, and the other user receives a clear rejection without corrupting data or
   causing a negative balance.

**Limits of Passing Input and Output Tests:**

As Edsger W. Dijkstra observed, *program testing can be used to show the presence
of defects, but never to show their absence*. Passing sequential I/O tests proves
only that the software behaves correctly for the exact inputs and isolated
states executed. It cannot detect race conditions, timing collisions, memory
leaks, or unexplored boundary combinations.

Test Data Design
----------------

Select data that distinguishes correct behavior from likely faults. Use
representative valid classes, invalid classes, boundaries and combinations
of state or permissions. For an allowed age range of 18 through 60, include
17, 18, 60 and 61, plus a representative interior value such as 35.

Use synthetic or appropriately masked records. Record the starting state and
reset method so a previous run cannot change the next test's meaning. For a
daily transfer limit, the amount already transferred is part of the test
data, not just the new transfer amount.

Keep the reusable case definition separate from each execution record. See
:ref:`test-case-lifecycle` for review, execution and maintenance, and
:ref:`requirements-based-testing` for deriving cases from written rules.

Stakeholders in Software Testing
---------------------------------

A stakeholder is any person or group that affects, performs, uses or is
affected by decisions and outcomes from testing. Stakeholders care about
different risks and evidence. Testing objectives should reflect business,
technical and user concerns.

Common stakeholders include developers, testers, project managers, business
analysts, end users and operations teams. Each group needs different evidence
from testing.

.. admonition:: Worked example — stakeholder perspectives in a timetable system

   A ferry timetable application runs on Windows and Linux. Passengers search
   routes, timetable staff publish schedule updates, and system administrators
   manage access rights.

   .. list-table:: Stakeholder testing objectives
      :class: wrapped-table
      :header-rows: 1
      :widths: 25 35 40

      * - Stakeholder
        - Primary interest
        - Testing objective
      * - Passengers
        - Fast, clear, accurate route information
        - Verify route queries return accurate departure times and legible schedules.
      * - Timetable staff
        - Integrity and persistence of schedule data
        - Ensure schedule updates are preserved and published correctly, even during network drops.
      * - Administrators
        - System security, permissions and availability
        - Confirm role-based access controls prevent unauthorized edits and the app installs reliably.

Objectives of Testing
---------------------

Testing objectives state what the team wants to learn or demonstrate through
testing:

- Detect failures and provide information about defects.
- Build confidence that requirements and user needs are satisfied.
- Support decisions about release risk and product quality.

Expected Outcomes and Test Oracles
-----------------------------------

The expected outcome describes the correct result or behavior that should
occur. A **test oracle** is the rule or source used to judge whether the
observed result is correct.

Possible oracles include requirements, policy rules, standards, a trusted
calculation or expert judgement. Without a reliable oracle, a tester may
execute the software but cannot confidently decide pass or fail.

For a deeper discussion of oracle types and the oracle problem, see
:ref:`test-oracles`.

Exhaustive Testing
------------------

Complete testing would examine every possible input, path, state, sequence,
timing and environment combination. For realistic software, the test space
grows too quickly to execute completely.

**Practical Limits of Exhaustive Testing:**

- Many inputs — even a single text field can accept an enormous number of
  values.
- Many paths — control flow creates exponential path combinations.
- Many states — the system can be in different states before each input.
- Many sequences — the order of operations matters.
- Many environments — hardware, operating systems and configurations vary.

The combination of these dimensions produces a test space that is far too
large to explore exhaustively. Testing therefore selects representative,
risky and important cases.

Sources for Selecting Test Cases
---------------------------------

Test cases should come from several information sources because no single
source exposes every type of risk:

- **Requirements and specifications** describe intended behavior.
- **Program structure** reveals branches, paths and internal conditions.
- **Users, defects, interfaces and environments** reveal practical risks.

.. list-table:: Four sources for test cases
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 35 40

   * - Test source
     - Example action
     - Expected evidence
   * - Requirements
     - Search a route with an approved schedule
     - Displayed departures match the approved timetable policy.
   * - Defect history
     - Simulate a network interruption during a schedule update
     - Transaction safely retries or aborts without partial data corruption.
   * - Interfaces
     - Send malformed timestamp or invalid route ID to the API
     - Controlled error response without unhandled crash or invalid database write.
   * - Environments
     - Execute the installation package on both Windows and Linux targets
     - Installation and service launch succeed across all supported platforms.

.. _white-box-and-black-box:

White-Box and Black-Box Testing
--------------------------------

These are the two fundamental approaches to selecting test cases.

Black-box testing
~~~~~~~~~~~~~~~~~

Black-box testing selects tests from requirements and observable behavior
without relying on internal code details.

- Typical techniques include equivalence classes, boundary values and
  decision tables.
- It can reveal missing or incorrect behavior but does not guarantee internal
  coverage.
- Sometimes called specification-based testing.

**Example:** A tester checks valid and invalid credentials according to the
login specification.

White-box testing
~~~~~~~~~~~~~~~~~

White-box testing selects tests using knowledge of the internal program
structure, logic or code.

- Typical targets include statement, branch, condition and path coverage.
- It helps reveal untested logic but may miss missing requirements.
- Sometimes called structure-based testing.

**Example:** A tester designs cases to execute both the true and false
branches of an ``if`` condition.

.. list-table:: White-box and black-box testing compared
   :header-rows: 1
   :widths: 25 35 35

   * - Aspect
     - White-box
     - Black-box
   * - Knowledge required
     - Internal code or structure
     - Requirements and external behavior
   * - Test basis
     - Statements, branches and paths
     - Inputs, outputs and business rules
   * - Main strength
     - Measures exercised logic
     - Evaluates user-visible behavior
   * - Main limitation
     - May miss missing requirements
     - May miss untested code paths
   * - Typical user
     - Developer or technical tester
     - Tester, business analyst or user

.. admonition:: Worked example — white-box or black-box?

   Test A checks marks 79, 80 and 81 because the grading requirement changes
   at 80. Test B is created after reading the code and forces both branches
   of the internal condition.

   ========  =========================================================
   Test      Classification
   ========  =========================================================
   Test A    Black-box boundary-value test derived from the external
             grading rule.
   Test B    White-box branch test derived from internal control flow.
   ========  =========================================================

   Both are useful: one validates required behavior; the other confirms
   execution of internal alternatives.

Equivalence Partitioning
~~~~~~~~~~~~~~~~~~~~~~~~

Equivalence partitioning divides the input domain into classes where the
system is expected to behave the same way. Testing one representative from
each class reduces the number of tests while covering the domain.

**Example:** For a marks field accepting 0–100:

- Valid class: 0–100 (test with, say, 50)
- Invalid class below: values < 0 (test with -1)
- Invalid class above: values > 100 (test with 105)

Boundary Value Analysis
~~~~~~~~~~~~~~~~~~~~~~~

Boundary value analysis focuses on the edges of equivalence classes, where
off-by-one and comparison faults are most common.

**Example:** For a grading boundary at 80:

- Test 79 (just below the boundary)
- Test 80 (at the boundary)
- Test 81 (just above the boundary)

.. legacy-anchor:: why-complete-branch-coverage-can-miss-boundary-faults

Boundary Faults Beyond Complete Branch Coverage
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A common misconception is that achieving 100% white-box statement or branch
coverage guarantees thorough testing. While branch coverage confirms that every
decision branch has been executed, it does not confirm that the decision
boundaries implemented in code match the approved specification or oracle.

.. admonition:: Worked example — car parking duration charges

   A car-parking system calculates charges from whole hours parked (1–12 hours).
   Policy rules:
   
   - Parking up to 3 hours costs BDT 50 per hour.
   - Parking beyond 3 hours costs BDT 40 per hour for the entire duration.
   - Durations outside 1–12 are rejected.

   The developer writes the following code:

   .. code-block:: python

      def calculate_parking_fee(hours: int):
          if hours < 1 or hours > 12:
              return "Invalid duration"
          elif hours < 3:        # Fault: policy states up to 3 hours (should be <= 3)
              return hours * 50
          else:
              return hours * 40

   **White-box branch test suite:**

   .. list-table::
      :header-rows: 1
      :widths: 15 25 30 30

      * - Input
        - Path Taken
        - Output
        - Branch Exercised
      * - ``hours = 0``
        - ``hours < 1``
        - "Invalid duration"
        - First ``if`` branch (True)
      * - ``hours = 2``
        - ``hours < 3``
        - ``100`` (2 × 50)
        - Second ``elif`` branch (True)
      * - ``hours = 4``
        - ``else``
        - ``160`` (4 × 40)
        - Final ``else`` branch (True)

   Every decision branch in the code is executed; **branch coverage is 100%**.
   However, the boundary value ``hours = 3`` is never tested. When ``hours = 3``:

   - The code enters the ``else`` branch and computes ``3 * 40 = 120``.
   - The approved policy oracle dictates: up to 3 hours costs BDT 50/hr, so
     ``3 * 50 = 150``.
   - A customer parking for exactly 3 hours is incorrectly undercharged!

.. admonition:: Worked example — art-print discount boundary

   An art-print service charges BDT 100 per print for quantities from 1 to 50.
   Quantities of 20 or more receive a 10% discount (BDT 90 per print).
   The developer writes ``if quantity > 20: return quantity * 90``.

   - A white-box test suite with quantities 10 and 30 achieves 100% branch
     coverage.
   - Black-box boundary value analysis derives tests at **19, 20 and 21**:
     - Quantity 19: BDT 1,900 (19 × 100; no discount).
     - Quantity 20: BDT 1,800 (20 × 90; discount applied).
     - Quantity 21: BDT 1,890 (21 × 90; discount applied).
   - Evaluating ``quantity = 20`` against the code reveals that it returns
     BDT 2,000 instead of BDT 1,800.

Black-box boundary value analysis is indispensable because it tests against the
**external oracle**, exposing logic faults that internal branch coverage misses.

.. admonition:: Worked example — integrated scenario

   A university registration system must enforce prerequisites, seat limits
   and payment status. It must remain responsive during peak registration and
   prevent two students from taking the final seat simultaneously.

   ====================  =============================================
   Question              Analysis
   ====================  =============================================
   Quality attributes    Functionality for rules, reliability for
                         continuity and concurrency, efficiency for
                         response under load.
   Black-box test        Eligible student requests the final available
                         seat and should receive one confirmed
                         registration.
   White-box test        Exercise both outcomes of the seat-availability
                         condition and the concurrency-control branch.
   Exhaustive testing    Unrealistic — combinations of students,
                         courses, payment states, timing and load
                         create an enormous test space.
   ====================  =============================================

Related Topics
--------------

- :doc:`software_quality` — quality definitions and attributes.
- :doc:`unit_and_component_testing` — applying these concepts at the unit
  level.
- :doc:`test_management` — planning, metrics and process models.
