.. _testing-fundamentals:

Testing Fundamentals
====================

Software testing checks whether a product behaves as specified and meets its
users' needs. This page covers the terminology, test case design, selection
strategies and the distinction between white-box and black-box testing.

For quality definitions and the five views of quality, see
:doc:`software_quality`.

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

**Why complete testing is usually impossible:**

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
