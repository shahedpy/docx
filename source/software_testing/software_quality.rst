.. _software-quality:

Software Quality
================

Software quality is the degree to which a software product satisfies stated
requirements, meets user needs and exhibits the characteristics expected for
its intended use. Quality includes both correct functions and desirable
non-functional behavior. Different stakeholders may judge the same product
differently.

.. admonition:: Example

   A university result system may calculate grades correctly but still have
   poor quality if it is slow, confusing or frequently unavailable.

Programming vs. Software Engineering
------------------------------------

Software quality requires viewing software through an engineering discipline
rather than as isolated programming:

- **Programming** focuses on writing source code to implement specific
  algorithms, logic and functions, often undertaken as an individual task.
- **Software engineering** applies a systematic, disciplined, quantifiable
  approach across the entire software life cycle. It encompasses requirement
  analysis, architectural design, verification and testing, configuration
  management, deployment, operational maintenance, and team collaboration.

.. admonition:: Worked example — community centre room booking

   A community centre develops a room-booking application. Rooms can be booked
   only when available for durations between one and four hours. The application
   must also handle changing opening hours post-deployment and provide operational
   runbooks and backup procedures.

   - **Programming aspect:** Writing the logic to check room availability and
     calculate booking fees.
   - **Software engineering aspect:** Analyzing user workflows, designing for
     maintainability so opening hours can change without altering core code,
     managing data consistency across concurrent requests, establishing
     backup/recovery runbooks, and verifying behavior across every life cycle
     stage.

Software Elements Beyond Program Code
-------------------------------------

Software is not merely executable code or scripts. A complete software product
comprises four essential elements:

.. list-table:: Software elements beyond program code
   :class: wrapped-table
   :header-rows: 1
   :widths: 28 72

   * - Element
     - Purpose and role in project
   * - Operating and configuration data
     - Master tables, room records, fee schedules, system limits and seed data
       needed for normal execution.
   * - User and technical documentation
     - Installation guides, user manuals, administration runbooks and API
       specifications that enable stakeholders to operate and maintain the system.
   * - Operational and recovery procedures
     - Backup scripts, disaster recovery instructions, health-check runbooks
       and rollback plans that safeguard system continuity.
   * - Test assets and quality records
     - Test cases, synthetic datasets, traceability matrices and verification logs
       that provide evidence of correct behavior.

Quality Assurance and Quality Control
--------------------------------------

**Quality assurance (QA)** consists of activities that provide confidence
that quality requirements will be fulfilled (see the `ISTQB glossary entry
<https://glossary.istqb.org/en_US/term/quality-assurance>`__). It often
focuses on processes and prevention, for example reviewing requirements,
improving development practices and checking that agreed procedures are
followed. QA reduces risk but cannot guarantee that a product has no defects.

**Quality control (QC)** evaluates the quality of a work product against
criteria (see the `ISTQB glossary entry
<https://glossary.istqb.org/en_US/term/quality-control>`__). Reviews,
inspections and software testing are examples of QC activities that can
reveal defects or unmet requirements. QA and QC support the same quality
goals, but they answer different questions:

.. list-table:: Quality assurance and quality control
   :class: wrapped-table
   :header-rows: 1
   :widths: 24 38 38

   * - Activity
     - Main question
     - Examples
   * - QA
     - Are the practices suitable to meet quality requirements?
     - Requirement reviews, standards, process assessment and improvement
   * - QC
     - Does this work product meet its criteria?
     - Reviews, inspections and executed tests

In this terminology, **QC** means *quality control*. Acceptance testing is a
separate testing level that supports an accept-or-reject decision; for user
and business acceptance, see :doc:`user_acceptance_testing`.

Testing Across the Development Life Cycle
-----------------------------------------

Quality assurance activities must not wait until all code is finished. Testing
and review activities occur across every life cycle phase:

.. list-table:: Life cycle testing and review activities
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 40 40

   * - Life cycle stage
     - Testing or review activity
     - Expected output
   * - Requirements
     - Review availability rules, duration limits and constraints
     - Unambiguous, testable rules and documented acceptance conditions
   * - Design
     - Inspect booking interfaces, concurrency handling and data schemas
     - Architectural defect reports and planned component interaction tests
   * - Implementation
     - Run automated unit tests for booking validation and duration rules
     - Unit test execution logs and code-level defect reports
   * - System build
     - Execute end-to-end room-booking workflows with concurrency checks
     - Auditable evidence that reservations, database updates and state changes succeed
   * - Maintenance
     - Perform regression testing and impact analysis after changing opening hours
     - Evidence that rule modifications work without causing regressions in existing features

Five Views of Software Quality
------------------------------

Each view answers a different question about what makes software good.

Transcendental view
~~~~~~~~~~~~~~~~~~~

Quality is an ideal of excellence that people recognize through experience,
even when they cannot define it precisely.

- Emphasizes overall excellence and professional feel.
- The judgement can be subjective and difficult to measure.

**Example:** A polished application feels dependable, coherent and
professional before the user measures any specific metric.

User view
~~~~~~~~~

Quality means fitness for use: software is high quality when it satisfies the
needs of its intended users in their actual context.

- Focuses on tasks, usefulness, satisfaction and ease of use.
- Different user groups may judge the same product differently.

**Example:** Students may consider a registration system high quality when
they can find courses and complete registration quickly.

Manufacturing view
~~~~~~~~~~~~~~~~~~

Quality means conformance to requirements, specifications, standards and the
defined development process.

- Focuses on building the product correctly and consistently.
- A deviation from the specification counts as a quality problem.

**Example:** If the rule requires a password of at least eight characters,
accepting seven characters violates this view.

Product view
~~~~~~~~~~~~

Quality is associated with measurable properties of the software product,
such as complexity, performance, defect density or resource usage.

- Allows quantitative comparison between products or versions.
- A strong metric does not automatically guarantee user satisfaction.

**Example:** Two applications can be compared by response time, memory use
and number of known defects.

Value-based view
~~~~~~~~~~~~~~~~

Quality reflects the balance among benefits, cost, time, risk and business
constraints.

- Asks whether the achieved quality is worth the cost and schedule.
- The best technical option may not provide the best overall value.

**Example:** A start-up may choose a stable solution with fewer optional
features so it can deliver safely within budget.

.. list-table:: Five quality views compared
   :header-rows: 1
   :widths: 18 30 30

   * - View
     - Main idea
     - Typical question
   * - Transcendental
     - Recognized excellence
     - Does the product feel professional?
   * - User
     - Fitness for use
     - Does it satisfy the intended user?
   * - Manufacturing
     - Conformance
     - Does it follow requirements and standards?
   * - Product
     - Measurable product attributes
     - Does it have superior measurable characteristics?
   * - Value-based
     - Quality relative to cost
     - Does it provide good quality at an acceptable price?

.. admonition:: Worked example — applying the five views

   A university selects an online class platform. It looks polished, is easy
   for students, follows the stated requirements, has low response time and
   fits the available budget.

   =============================  ====================
   Observation                    Quality view
   =============================  ====================
   Polished appearance            Transcendental
   Easy for students              User
   Follows requirements           Manufacturing
   Low response time              Product
   Fits available budget          Value-based
   =============================  ====================

   If students cannot complete exams easily, the **user view** matters most
   because the platform fails its primary purpose.

Static and Dynamic Quality Assessment
--------------------------------------

Quality can be assessed without running the software (static) or by executing
it and observing its behavior (dynamic).

.. list-table:: Static and dynamic assessment
   :header-rows: 1
   :widths: 25 35 35

   * - Aspect
     - Static assessment
     - Dynamic assessment
   * - Program execution
     - Not required
     - Required
   * - Main focus
     - Artifacts and structure
     - Actual runtime behavior
   * - Typical finding
     - Ambiguity or unsafe code
     - Failure or performance problem
   * - Examples
     - Review, inspection, static analysis
     - Functional, performance and reliability tests
   * - Can start when
     - Requirements or design exist
     - Executable software exists

**Static assessment strengths and limitations**

- Can start before executable software exists.
- Finds many problems early.
- Can examine every listed rule or code path.
- Cannot show actual runtime behavior.
- May report warnings that are not real failures.
- Cannot replace execution-based evidence.

**Dynamic assessment strengths and limitations**

- Shows how the software actually behaves.
- Reveals runtime failures and performance problems.
- Supports realistic user scenarios.
- Requires an executable component or system.
- Covers only the selected inputs and paths.
- May miss defects that tests do not trigger.

.. admonition:: Worked example — choosing an assessment category

   A team has an SRS, design model and incomplete source code. No working
   build exists. The team wants to identify ambiguous rules now and later
   verify response time under 2,000 simultaneous users.

   =======================  ========================================
   Activity                 Assessment category
   =======================  ========================================
   Ambiguous rules          Static review or inspection — documents
                            can be examined before execution.
   Response time            Dynamic performance testing — response
                            time exists only during execution.
   =======================  ========================================

   Static work prevents early defects; dynamic work provides evidence of
   runtime behavior. One category does not replace the other.

Six Software Quality Attributes
--------------------------------

The following attributes are widely used to evaluate a software product's
overall quality. They are based on the ISO/IEC 9126 quality model.

Functionality
~~~~~~~~~~~~~

The capability of software to provide functions that satisfy stated and
implied needs under specified conditions.

- Ask whether the required operation exists and produces the correct result.
- Consider completeness, correctness and suitability.

**Example:** A result system calculates grades correctly, rejects invalid
marks and produces the required report.

Reliability
~~~~~~~~~~~

The capability of software to maintain an acceptable level of operation under
specified conditions for a stated period.

- Reliability concerns continuity and frequency of failure.
- A correct feature may still be unreliable if it often stops working.

**Example:** An online examination system accepts and preserves answers
throughout the examination without interruption.

Usability
~~~~~~~~~

The capability of software to be understood, learned and used effectively by
intended users.

- Consider learnability, clarity, efficiency of interaction and
  accessibility.
- A feature can be functionally correct but difficult to use.

**Example:** A first-time student can find the course-registration option
without needing technical training.

Efficiency
~~~~~~~~~~

The capability of software to provide appropriate performance relative to
time and computing resources.

- Consider response time, throughput, memory, CPU and network use.
- Efficiency expectations depend on the operating context.

**Example:** A search page returns results quickly without consuming
excessive server memory.

Maintainability
~~~~~~~~~~~~~~~

The ease with which software can be analyzed, corrected, improved or adapted
when requirements change.

- Good structure, documentation and modular design reduce change risk.
- Maintainability matters throughout the product's lifetime.

**Example:** A grading rule changes in one controlled module rather than in
many scattered files.

Portability
~~~~~~~~~~~

The ease with which software can be transferred or adapted to another
supported platform or environment.

- Portability may involve operating systems, devices, browsers or deployment
  platforms.
- Dependencies and environment assumptions affect portability.

**Example:** A desktop application works on supported Windows and Linux
environments with limited modification.

.. list-table:: Quality attributes at a glance
   :header-rows: 1
   :widths: 20 35 30

   * - Attribute
     - Main question
     - Example indicator
   * - Functionality
     - Does it do the required work?
     - Correct result and complete feature
   * - Reliability
     - Does it keep working?
     - Failure frequency and availability
   * - Usability
     - Can intended users operate it?
     - Task success and learning time
   * - Efficiency
     - Does it use resources well?
     - Response time and memory use
   * - Maintainability
     - Can it be changed safely?
     - Effort per change and defect rate
   * - Portability
     - Can it run elsewhere?
     - Migration effort and platform count

.. admonition:: Worked example — identifying quality attributes

   A banking application calculates interest correctly but crashes during peak
   hours. New users cannot locate transfers, reports load slowly, and
   changing a fee rule requires edits in six modules.

   ==========================  ==========================
   Observation                 Quality attribute
   ==========================  ==========================
   Correct calculation         Functionality is strong
   Peak-hour crashes           Reliability is weak
   Hard-to-find transfers      Usability is weak
   Slow reports                Efficiency is weak
   Six-module fee change       Maintainability is weak
   ==========================  ==========================

   Crashing during peak hours is the greatest operational risk because it can
   cause failed or half-complete transfers and service unavailability.

.. admonition:: Worked example — seed-order application quality evaluation

   A gardening club selects an application for seed orders. Members find it
   visually professional, fits their budget, and correctly calculates orders
   using less memory than alternatives. However, reports run slowly, new members
   struggle to locate cancellations, sessions occasionally terminate unexpectedly,
   and changing a delivery fee rule requires modifying four separate source files.

   .. list-table:: Quality attributes and assessment activities
      :class: wrapped-table
      :header-rows: 1
      :widths: 22 22 56

      * - Concern
        - Quality attribute
        - Assessment activity and evidence
      * - Slow reports
        - Efficiency
        - Run representative reports under load; measure response latency and server utilization against agreed SLAs.
      * - Hard-to-find cancellation
        - Usability
        - Conduct usability evaluation with first-time members; measure task completion rate and time to cancel.
      * - Interrupted sessions
        - Reliability
        - Execute endurance and network-loss testing; observe session state recovery and error persistence.
      * - Scattered fee rule edits
        - Maintainability
        - Perform static code inspection and dependency analysis; assess architectural modularity and change impact.

   **Why correct calculations alone cannot establish quality:**
   Correct calculations satisfy only functional correctness (manufacturing view).
   If members cannot navigate cancellations easily, reports stall, sessions drop
   unreliably, or minor rule updates require scattered code edits, the software
   fails critical usability, efficiency, reliability, and maintainability expectations.

Error, Fault, Defect and Failure
---------------------------------

These terms describe related but different points in the chain from a human
mistake to externally observed incorrect behavior. Clear terminology improves
defect reporting and root-cause analysis. Different references may use
*fault* and *defect* as near-synonyms; state the intended meaning
consistently.

**How a software problem propagates:**

1. **Human error** — the programmer misunderstands or makes a mistake.
2. **Fault or defect** — incorrect code, design or logic is introduced.
3. **Incorrect state** — execution activates the fault and produces a wrong
   internal state.
4. **Observed failure** — the incorrect state reaches an output that a user
   or tester can observe.

A fault causes a failure only when execution activates it and the incorrect
state reaches an observable output.

**Error**
   An incorrect internal state of the software that may eventually lead to a
   failure. *Example:* the system incorrectly calculates total marks as 79
   instead of 85.

**Fault**
   The cause of an error — usually a mistake in the program code, design or
   logic. *Example:* a student receives A+ for marks ≥ 80, but the code
   uses ``if (marks > 80)`` instead of ``if (marks >= 80)``.

**Defect**
   Any flaw, mistake or imperfection in software that can cause incorrect
   behavior. *Example:* the grading module does not reject marks of 800,
   violating the boundary ``0 ≤ marks ≤ 100``. *Bug* is an informal term
   commonly used for a defect. The observed mismatch with expected behavior
   is a failure; a defect may cause that failure when execution activates it.

**Failure**
   The software produces an incorrect result or behaves differently from what
   is specified. *Example:* a student obtains 85 marks, but the system
   displays grade B instead of A+.

.. admonition:: Worked example — student result processing

   A university grading system assigns A+ when marks are 80 or above. A
   developer writes ``if marks > 80``. During testing, a student with 80
   receives A instead of A+.

   =============  =====================================================
   Term           Analysis
   =============  =====================================================
   Error          The developer misunderstood or incorrectly implemented
                  the boundary rule.
   Fault/defect   The code contains ``>`` instead of ``>=`` at 80.
   Failure        The system assigns A when the input is exactly 80.
   =============  =====================================================

   A test using marks of 85 would not reveal this problem because 85 > 80
   is true under both the correct and incorrect conditions. The boundary
   value 80 is needed.

Software Reliability
---------------------

Software reliability is the probability that software operates without
failure for a specified period under specified conditions.

- Reliability depends on the operating environment and usage profile.
- A system can contain defects yet appear reliable if normal use rarely
  activates them.

**Example:** An examination system is reliable when it consistently accepts
and preserves answers throughout the stated examination period.

**Factors that influence reliability:**

1. **Defects** in the code.
2. **Usage profile** — which features are used and how often.
3. **Environment** — hardware, network, load and operating conditions.
4. **Recovery** mechanisms and their effectiveness.
5. **Changes** — new releases can introduce or remove defects.
6. **Testing** — what was and was not covered.

For reliability formulas and calculations, see :ref:`reliability-testing`.

Related Topics
--------------

- :doc:`testing_fundamentals` — test terminology, test cases and selection
  approaches.
- :doc:`system_testing` — system-level quality evaluation including
  reliability testing.
- :doc:`SDLC Models <../software_engineering/sdlc_models>` — development
  life cycle models that include quality activities.
