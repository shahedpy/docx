.. _user-acceptance-testing:

User and Acceptance Testing
===========================

User testing asks intended users or their representatives to evaluate
realistic tasks. Acceptance testing evaluates agreed conditions for delivery
or operational use and supports a recorded acceptance decision. A system can
pass technical tests yet fail to support the work its users need to perform.

Read :doc:`testing_fundamentals` and :doc:`release_testing` first. Use the
:doc:`Software Requirements Specification
<../system_analysis_and_design/software_requirements_specification>` guide
for writing acceptance criteria and linking them to requirements.

Forms of User Testing
---------------------

.. list-table:: Choose evidence for the acceptance question
   :class: wrapped-table
   :header-rows: 1
   :widths: 23 40 37

   * - Form
     - Main question
     - Participants and setting
   * - Alpha testing
     - What problems appear in controlled use before wider exposure?
     - Representative users or an independent test group at the developing
       organization's site or controlled environment
   * - Beta testing
     - What problems appear in actual user environments?
     - Selected external users working in their own settings
   * - User Acceptance Testing (UAT)
     - Can intended users complete the required business work?
     - Authorized user representatives using realistic workflows and data
   * - Business Acceptance Testing (BAT)
     - Does the solution support business policies, value and operations?
     - Business owners and process experts checking agreed business outcomes

UAT and BAT overlap; organizations may combine them under one acceptance
process. Here, BAT names the business-policy and outcome focus rather than
a universally separate test level. For example, a refund workflow may be
usable while missing the mandatory manager approval for high-value returns.

.. list-table:: UAT and BAT compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 40 40

   * - Area
     - User Acceptance Testing (UAT)
     - Business Acceptance Testing (BAT)
   * - Main question
     - Can users complete required business work?
     - Does the solution meet business goals and rules?
   * - Focus
     - User workflows, task usability and operational readiness
     - Business value, regulatory policy and operating rules
   * - Decision owner
     - User representatives and operational teams
     - Business owner or executive sponsor
   * - Evidence
     - Completed tasks, user feedback and acceptance results
     - Rule compliance, financial audits and business outcomes

Alpha testing often has immediate internal support and a controlled build.
Beta testing exposes device, configuration and usage differences that are
hard to reproduce internally. Define participants, reporting channels,
support arrangements and the feedback period. Record task success,
difficulty, defects and preferences separately.

.. list-table:: Alpha and beta testing compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 40 40

   * - Area
     - Alpha testing
     - Beta testing
   * - Participants
     - Internal staff, developers and test team
     - Selected external users and customer segments
   * - Environment
     - Controlled site or lab environment
     - Real user hardware, platforms and network settings
   * - Timing
     - Before beta testing and external release
     - Near-final product before full deployment
   * - Support
     - Immediate internal developer support
     - Limited monitoring, helpdesk and feedback forms
   * - Main result
     - Early defects resolved before exposure
     - Real-world feedback, unexpected usage and compatibility issues

Alpha may precede beta, followed by an acceptance review, but this is not a
required universal sequence. Beta participation and favorable feedback do
not establish that every acceptance criterion was tested or passed.

.. admonition:: Worked example — four evaluation activities in volunteer management

   A community volunteer-management portal nears release. The team organizes
   evaluation into four distinct activities:

   .. list-table:: Four evaluation activities in practice
      :class: wrapped-table
      :header-rows: 1
      :widths: 15 28 57

      * - Evaluation
        - Participants & Setting
        - Purpose and Focus
      * - **Alpha**
        - Internal coordinators on a controlled staging server
        - Identify critical functional and usability flaws before exposing the system externally.
      * - **Beta**
        - Selected volunteer users on their personal mobile devices
        - Assess real-world usability, unexpected device behaviors, and connectivity issues across diverse hardware.
      * - **UAT**
        - Branch operational staff in realistic branch offices
        - Validate that staff can complete daily operational tasks (volunteer shift assignment, attendance logging).
      * - **BAT**
        - Operations director and business stakeholders
        - Verify business policy compliance—specifically confirming that volunteer shifts exceeding 8 hours mandate supervisor approval.

Prepare Acceptance Testing
--------------------------

Agree on the scope, decision authority and entry conditions before asking
users to execute tests.

.. list-table:: Responsibilities
   :class: wrapped-table
   :header-rows: 1
   :widths: 28 72

   * - Role
     - Contribution
   * - Business owner or sponsor
     - Approves scope, mandatory criteria and the final business decision.
   * - User representative
     - Performs realistic tasks and reports outcomes and difficulty.
   * - Business analyst
     - Resolves business rules and requirement links.
   * - Tester
     - Prepares cases, data, evidence and defect records.
   * - Developer
     - Helps diagnose problems without deciding the user's result.

.. list-table:: Acceptance test entry criteria
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 70

   * - Entry criterion
     - Reason
   * - Stable identified build
     - Everyone evaluates the same reproducible version without shifting baselines.
   * - System testing completed
     - Known technical blockers do not waste user time or corrupt UAT results.
   * - Acceptance scope approved
     - Users know which business processes, roles and features matter for sign-off.
   * - Environment and data ready
     - Accounts, permissions and test datasets represent real operational use.
   * - Participants available
     - Authorized business users and stakeholders can complete and approve tests.

For a hospital appointment portal, include receptionists, clinicians and
patient representatives where their workflows are in scope. Test booking,
schedule changes and cancellation. Capture the appointment state,
notifications, permission checks and user observations needed for approval.
Similarly, before payroll UAT, create employee records, applicable tax rules
and manager accounts for the selected month.

.. _uat-readiness-checklist:

UAT Readiness Checklist
~~~~~~~~~~~~~~~~~~~~~~~

Before inviting users to begin acceptance testing, verify all readiness
prerequisites:

.. list-table:: UAT readiness checklist
   :class: wrapped-table
   :header-rows: 1
   :widths: 25 75

   * - Checklist item
     - Requirement and verification
   * - Build stability
     - A stable, identified candidate build with system testing completed and known defects triaged.
   * - Approved scope & criteria
     - Formally agreed business processes, user roles and measurable acceptance criteria.
   * - Authorized participants
     - Trained business users, clerks, supervisors and managers with authority to evaluate workflows.
   * - Environment baseline
     - Dedicated, production-like acceptance environment isolated from active development deployments.
   * - Controlled test data
     - Versioned, realistic synthetic records (e.g. customer accounts, repair orders, tax rules) and role permissions.
   * - Decision ownership
     - Agreed defect severity classification, exit thresholds, and identified business sign-off authority.

Apply Clear Acceptance Criteria
-------------------------------

Agree on observable outcomes before execution. Include successful business
results, rejection behavior and relevant quality limits. Avoid judging
against criteria invented after observing the result.

.. list-table:: Clear acceptance criteria vs weak statements
   :class: wrapped-table
   :header-rows: 1
   :widths: 30 70

   * - Weak statement
     - Clear criterion
   * - The form is easy to use
     - A trained clerk completes the specified form without assistance in five minutes using the agreed dataset.
   * - Payment is secure
     - Only an authorized manager can approve high-value transactions; each approval logs actor, timestamp and decision in the tamper-evident audit record.
   * - The report is fast
     - Under the agreed 300-user concurrent workload for 30 minutes, p95 report time remains below 3.0 seconds.
   * - Tracking is easy (repair service)
     - A trained clerk creates a valid repair job without assistance within four minutes, with all required fields persisted.
   * - Status updates are fast (repair service)
     - At 150 concurrent staff for 30 minutes, p95 status update time remains below 2.0 seconds with zero lost updates.

.. list-table:: Example acceptance checks
   :class: wrapped-table
   :header-rows: 1
   :widths: 27 73

   * - Concern
     - Observable criterion
   * - Task usability
     - A trained clerk completes the specified form without assistance in
       five minutes using the agreed dataset.
   * - Approval control
     - Only an authorized manager can approve a high-value return; approval
       stores the actor, time and decision in the audit record.
   * - Refund correctness
     - An approved return creates one refund for the agreed amount; repeating
       the submission does not create another refund.
   * - Report performance
     - Under the agreed 300-user workload for 30 minutes, p95 report time
       remains below three seconds.

These criteria cover specific risks. For example, an authorization-and-audit
check alone does not establish that an entire payment system is secure.

Execute and Decide
------------------

1. **Plan:** Confirm business scope, criteria, roles and the identified build.
2. **Design:** Turn criteria into normal, alternative and exception cases;
   use :ref:`scenario-testing` for realistic task sequences.
3. **Prepare:** Set up users, permissions, data and the agreed environment.
4. **Execute:** Record actual results, :ref:`test-result-statuses`, evidence
   and defects. Keep blocked and untested work visible.
5. **Decide:** Have the authorized owner record acceptance, rejection/hold
   or conditional acceptance against the agreed exit rules.
6. **Follow up:** Correct failures, retest them and run affected regression
   tests before a new decision. Preserve the original and repeat results.

An acceptance record identifies the build, scope, criteria, results, open
defects, remaining risks, decision owner and date. Conditional acceptance
must name the accepted issues, workarounds, owners and follow-up conditions;
it must not silently waive a mandatory criterion.

.. list-table:: Concrete UAT task designs for repair-tracking system
   :class: wrapped-table
   :header-rows: 1
   :widths: 12 18 35 35

   * - Task ID
     - User Role
     - Steps and Actions
     - Expected Outcome and Evidence
   * - UAT-01
     - Intake Clerk
     - 1. Log in. 2. Enter customer details and furniture item. 3. Select repair type. 4. Submit job.
     - System creates unique repair ID; job status displays as "Open"; intake confirmation receipt printed/emailed.
   * - UAT-02
     - Repair Technician
     - 1. Search repair ID. 2. Change status to "In Progress". 3. Add diagnostic notes and parts needed. 4. Save update.
     - Status updates instantly; technician timestamp logged in audit history; customer receives SMS status update.

.. admonition:: Worked example — finance system acceptance

   Fee calculations pass, but scholarship approval creates no required audit
   record. A report takes 12 seconds against an agreed five-second limit
   under the same test conditions.

   Both mandatory criteria fail. Hold acceptance, link the evidence to the
   criteria and defects, correct the audit and performance problems, then
   repeat those checks and affected business workflows. Passing calculations
   do not cancel either failure.

Acceptance Testing and TDD
--------------------------

Acceptance tests express business outcomes and support acceptance decisions;
users, analysts and testers commonly collaborate on them. Tests in
:ref:`test-driven-development` usually guide implementation of a small
behavior through the red–green–refactor cycle. Both can be automated, but a
passing unit-level TDD suite does not replace evidence that users can
complete their business workflows.

.. list-table:: Acceptance tests and TDD compared
   :class: wrapped-table
   :header-rows: 1
   :widths: 20 40 40

   * - Area
     - Acceptance test
     - TDD test
   * - Main purpose
     - Confirm business acceptance and readiness for deployment
     - Guide detailed design and implementation of production code
   * - Typical writer
     - Business users, business analysts and testers
     - Developers and technical testers
   * - Scope
     - Complete business workflow, user scenario or acceptance criterion
     - Small unit of code behavior (function, method or class)
   * - Timing
     - Defined before acceptance execution; evaluated against candidate build
     - Written before writing the production code (red–green–refactor)
   * - Result provided
     - Auditable business acceptance evidence
     - Fast design feedback and automated unit regression suite

Related Topics
--------------

- :doc:`release_testing` — combine acceptance findings with release evidence.
- :doc:`test_management` — lifecycle, results, environment and effectiveness.
- :doc:`unit_and_component_testing` — the canonical TDD workflow.

Further Reading
---------------

- `ISTQB Acceptance Testing syllabus
  <https://istqb.org/wp-content/uploads/2024/11/ISTQB-CT-AcT_Syllabus_v1.0_2019.pdf>`_
  — acceptance criteria, collaboration and the limits of beta feedback.
- `ISTQB Foundation Level syllabus, version 3.1.1
  <https://istqb.org/wp-content/uploads/2024/11/ISTQB-CTFL_Syllabus_2018_v3.1.1.pdf>`_
  — definitions and distinctions for alpha and beta testing.
