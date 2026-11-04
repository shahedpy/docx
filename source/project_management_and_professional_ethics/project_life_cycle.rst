.. _pmpe-project-life-cycle:

Project Life Cycle and Process Groups
=====================================

The **Project Life Cycle (PLC)** refers to the structured sequence of phases
that a software project passes through from initial inception to final delivery
and archival. It establishes the organizational and managerial framework within
which technical engineering occurs, ensuring that business value is delivered
within agreed constraints.

.. figure:: assets/project-life-cycle-phases.svg
   :alt: Interactive animated pipeline showing the five phases of the Project Life Cycle: Initiation, Planning, Execution, Monitoring and Controlling, and Closure, along with Stage-Gate governance reviews, adaptive feedback loops, and operational maintenance handover.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Project Life Cycle manages business governance and stage-gates, enclosing technical engineering while transitioning into operational maintenance.

PLC vs. SDLC: Understanding the Difference
------------------------------------------

Engineers frequently confuse the **Project Life Cycle (PLC)** with the **Software
Development Life Cycle (SDLC)**. They operate at distinct conceptual levels:

.. list-table:: Project Life Cycle (PLC) vs. Software Development Life Cycle (SDLC)
   :header-rows: 1
   :widths: 20 40 40

   * - Dimension
     - Project Life Cycle (PLC)
     - Software Development Life Cycle (SDLC)
   * - **Primary Focus**
     - Business governance, budget, schedule, resource management, stakeholder
       alignment, and legal/contractual closure.
     - Technical product engineering: requirements specification, architecture,
       coding, unit testing, integration, and deployment.
   * - **Phases**
     - Initiation, Planning, Execution, Monitoring & Controlling, and Closure.
     - Requirements, Analysis, Design, Implementation, Testing, Deployment,
       Maintenance.
   * - **Role**
     - The business and governance "envelope" that authorizes and funds the work.
     - The engineering process that builds the software artifact inside the
       project envelope.
   * - **Lifespan**
     - Ends when the project contract or deliverable is officially accepted and
       closed.
     - Continues across the entire software product lifespan, including ongoing
       releases and maintenance.

.. note::

   **Curriculum Distinction (3 Phases vs. 5 Process Groups):**
   While the PMBOK governance lifecycle documented below consists of 5 process
   groups (Initiation, Planning, Execution, Monitoring & Controlling, Closure),
   classical curricula (such as **LESSON 1**) structure project management across
   three foundational phases: **Planning, Scheduling, and Controlling**. In that
   tripartite model, technical execution is the operational activity governed
   between Scheduling and Controlling. For deep coverage, see
   :doc:`three_phases_of_project_management`.

   Additionally, an iterative or Agile project executes multiple mini-SDLC iterations
   (sprints) inside the overarching PLC Execution and Monitoring & Controlling
   phases.

Phase 1: Project Initiation
---------------------------

Initiation evaluates whether a technical idea is viable and justifies
organizational investment before funding and team allocation.

Key Activities
~~~~~~~~~~~~~~

1. **Define Project Objectives:** Formulate high-level business goals using
   :ref:`SMART criteria <pmpe-fundamentals>`.
2. **Identify Initial Stakeholders:** Document primary sponsors, client leads,
   and regulatory authorities.
3. **Conduct Feasibility Analysis:**

   - *Technical Feasibility:* Can the system be built with current technology,
     tooling, and team capabilities?
   - *Economic Feasibility:* Does the projected financial return (or cost
     savings) justify development costs?
   - *Operational Feasibility:* Will the target users adopt the software, and
     does the organization possess the operational capacity to support it?
   - *Schedule Feasibility:* Can the product be delivered before the market
     window closes or regulatory deadlines arrive?

4. **Develop the Business Case:** Calculate Return on Investment (ROI), Net
   Present Value (NPV), and Payback Period to justify capital expenditure.
5. **Issue the Project Charter:** The formal document that officially authorizes
   the project, names the project manager, defines authority boundaries, and
   secures initial budget.

Phase 2: Project Planning
-------------------------

Planning translates the project charter into a comprehensive, actionable
blueprint for execution. A plan is not a static prediction; it is an engineering
baseline against which progress is measured.

Key Activities
~~~~~~~~~~~~~~

1. **Scope Baseline:** Write the Scope Statement and build the :doc:`Work Breakdown
   Structure (WBS) <work_breakdown_structure>` to decompose deliverables into manageable work packages.
2. **Activity Scheduling:** Sequence tasks, identify dependencies, calculate
   critical paths using PERT/CPM, and construct Gantt charts.
3. **Resource and Cost Estimation:** Estimate developer hours, infrastructure
   costs, third-party API licenses, and establish the Cost Baseline.
4. **Risk Management Planning:** Identify potential hazards, assign probabilities
   and impacts, and design mitigation strategies.
5. **Quality and Test Planning:** Define acceptance criteria, test environments,
   and quality metrics aligned with :doc:`software testing <../software_testing/software_quality>`.
6. **Communications Plan:** Establish meeting cadences (daily standups, sprint
   reviews, steering committee updates) and escalation pathways.

Phase 3: Project Execution
--------------------------

Execution is the phase where team members build the software deliverables. The
project manager coordinates people, resources, and technical workflows.

Key Activities
~~~~~~~~~~~~~~

1. **Directing Technical Work:** Implement features according to architecture
   specifications and user stories.
2. **Team Leadership and Facilitation:** Unblock developers, manage technical
   collaborations, and resolve interpersonal or priority conflicts.
3. **Quality Assurance:** Execute code reviews, automated CI test suites, and
   security scans to ensure code conforms to team standards.
4. **Stakeholder Communication:** Share sprint demos and working software
   increments to maintain continuous stakeholder alignment.
5. **Procurement Management:** Provision cloud infrastructure, acquire SSL/TLS
   certificates, and manage third-party vendor contracts.

Phase 4: Project Monitoring and Controlling
-------------------------------------------

Monitoring and Controlling runs concurrently with Execution. It observes project
performance, detects variances against the plan, and takes corrective actions.

Key Activities
~~~~~~~~~~~~~~

1. **Track Project KPIs:** Monitor velocity, burn-down/burn-up rates, test pass
   rates, defect arrival curves, and budget expenditure.
2. **Perform Earned Value Management (EVM):** Calculate Schedule Variance (SV)
   and Cost Variance (CV) to determine whether the project is ahead or behind.
3. **Mitigate Scope Creep:** Prevent unapproved, uncontrolled feature additions
   from expanding the project scope without corresponding budget and schedule
   adjustments.
4. **Change Control Management:** Route proposed requirement changes through a
   formal Change Control Board (CCB) to evaluate cost, risk, and delivery impact.
5. **Quality Control:** Validate that completed increments satisfy the Definition
   of Done (DoD) and meet acceptance tests.

.. tip::

   For deep coverage of monitoring mechanisms, variance formulas, and feedback
   interventions, see :doc:`project_control_cycle`.

Phase 5: Project Closure
------------------------

A software project does not simply fade away; it requires formal closure to
release liabilities, hand over operational responsibilities, and preserve
organizational knowledge.

Key Activities
~~~~~~~~~~~~~~

1. **Product Handover and Deployment:** Deploy the release candidate to
   production, complete data migrations, and configure live DNS routing.
2. **Client and Stakeholder Sign-Off:** Conduct formal User Acceptance Testing
   (UAT) and secure written sign-off confirming acceptance criteria are met.
3. **Post-Project Evaluation (Retrospective):** Analyze what went well, what
   failed, and document root causes for estimation discrepancies.
4. **Operational Transition:** Hand over runbooks, monitoring dashboards, and
   incident response procedures to DevOps or site reliability engineering (SRE).
5. **Resource and Contract Release:** Offboard contractor accounts, de-provision
   temporary cloud environments, and close vendor contracts.
6. **Archive Documentation and Assets:** Archive Git repository tags, release
   artifacts, architecture decision records (ADRs), and compliance reports.

Stage-Gate Reviews (Phase-Gate Process)
---------------------------------------

To prevent projects from continuing blindly into costly phases when assumptions
fail, mature organizations enforce **Stage-Gate (or Phase-Gate) Reviews** at the
boundary of each phase:

.. list-table:: Stage-Gate entry and exit criteria
   :header-rows: 1
   :widths: 20 40 40

   * - Gate
     - Decision Focus
     - Key Deliverables Required
   * - **Gate 1: Inception to Planning**
     - Should the organization invest time and resources in detailed planning?
     - Approved Project Charter, Business Case, Feasibility Study.
   * - **Gate 2: Planning to Execution**
     - Is the plan realistic, baseline-funded, and technically sound?
     - Scope Statement, WBS, Schedule Baseline, Risk Register.
   * - **Gate 3: Execution to Release**
     - Is the software technically ready, secure, and accepted by QA?
     - Passing test suites, security audit reports, staging sign-off.
   * - **Gate 4: Release to Closure**
     - Has the client accepted the product and is the operational team ready?
     - Formal UAT sign-off, production deployment, operations handover.

At each gate, decision-makers have four options: **Go** (proceed to next phase),
**Kill** (terminate project to prevent further losses), **Hold** (pause pending
market/funding clarity), or **Rework** (revise deliverables before reassessment).

Related Topics
--------------

- :doc:`work_breakdown_structure` — Hierarchical tree decomposition, divide-and-conquer strategy, 100% rule, and parallel team execution.
- :doc:`fundamentals` — Project characteristics and stakeholder dynamics.
- :doc:`three_phases_of_project_management` — Classical tripartite model from LESSON 1: Planning, Scheduling, and Controlling.
- :doc:`project_control_cycle` — Closed-loop variance analysis and corrective action workflows.
- :doc:`planning_estimation_and_risk` — WBS design, PERT/CPM calculations, and risk trees.
- :doc:`information_systems_ethics` — Five moral dimensions in technical systems.
- :doc:`applied_scenarios` — 50 applied scenario-based case studies and problem sets.
- :doc:`../software_engineering/sdlc_models` — Technical lifecycle implementations (Waterfall, V-model, Agile, Scrum).
- :doc:`../software_testing/release_testing` — Acceptance testing and release evidence criteria.

References
----------

- Kerzner, H. *Project Management: A Systems Approach to Planning, Scheduling, and Controlling*. Wiley.
- Project Management Institute. *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*.
- Cooper, R. G. *Stage-Gate Systems for New Product Success*. Marketing Management.
