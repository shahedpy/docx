.. _sdlc-models:

Software Development Life Cycle (SDLC) Models
=============================================

An SDLC model describes how a team organizes requirements, design,
implementation, testing, delivery, and maintenance. These activities occur
in every model; what changes is their order, how often the team revisits them,
and when users can inspect working software.
For recording verifiable software requirements, see the :doc:`Software
Requirements Specification
<../system_analysis_and_design/software_requirements_specification>`.

This guide compares Waterfall, the V-model, incremental development, and
Agile approaches, including Extreme Programming (XP) and Scrum.

Waterfall Model
---------------

Waterfall organizes work into successive phases. A typical sequence is
requirements, design, implementation, testing, deployment, and maintenance.
Each phase produces work that the next phase uses. Teams may still revisit an
earlier phase when they discover a problem, but late changes can be costly
because downstream work depends on earlier decisions.

**Strengths**

- Clear phase boundaries, deliverables, and review points.
- Useful when the scope and acceptance criteria are stable and known early.
- Supports projects that require formal documentation and approvals.

**Trade-offs**

- Users may not see integrated working software until late in the project.
- Feedback on requirements and design can arrive after substantial work.
- Changes can require revising multiple completed deliverables.

**Choose it when** requirements are stable, the work is well understood, and
formal phase approvals are more valuable than frequent scope changes. Plan
early validation of important assumptions even in a sequential project.

V-model
-------

The V-model pairs development activities with corresponding test activities.
Test planning begins while requirements and designs are defined; execution
of those tests follows implementation. It emphasizes traceability from each
requirement or design decision to a way of checking it.

.. figure:: assets/sdlc-model-comparison.svg
   :alt: The V-Model SDLC diagram illustrates development phases descending from requirements to module design and implementation, then ascending through unit, integration, system, and acceptance testing with horizontal correspondence arrows.
   :align: center
   :width: 100%
   :class: topic-infographic

   Development activities mirror testing activities across the V.

.. list-table:: Typical V-model pairings
   :header-rows: 1
   :widths: 50 50

   * - Development activity
     - Corresponding test activity
   * - Requirements
     - Acceptance testing
   * - System design
     - System testing
   * - Architecture or component design
     - Integration testing
   * - Module design
     - Unit testing

Implementation sits between the design and test sides of the V. These
pairings are a planning aid, not a claim that testing must wait until coding
ends: reviews, prototypes, and other early checks can expose problems sooner.

**Strengths**

- Makes test coverage and acceptance criteria explicit early.
- Helps teams trace failures back to requirements or design decisions.
- Provides clear evidence for projects with formal verification needs.

**Trade-offs**

- A staged plan still makes changing requirements expensive.
- Late execution of system-level tests can reveal costly integration issues.
- Test plans alone do not guarantee defect prevention or product fit.

**Choose it when** requirements are stable and evidence linking requirements,
design, and tests is important. For safety-critical work, use the applicable
domain standards and assurance practices in addition to a life cycle model.

Incremental Model
-----------------

Incremental development delivers a usable subset of the product first, then
adds capabilities in later increments. Each increment requires enough design,
implementation, testing, and integration to work with what already exists.
An increment can use a sequential or an iterative process internally;
*incremental* describes delivery in parts, while *iterative* describes
revisiting and improving work.

A practical sequence is:

1. Identify the smallest useful capability and the interfaces it needs.
2. Build, test, integrate, and deliver that capability.
3. Gather feedback and revise the plan for the next increment.
4. Repeat while maintaining a working, integrated product.

**Strengths**

- Delivers useful software before the full scope is complete.
- Allows feedback from one release to influence the next.
- Limits the amount of change and testing in each delivery.

**Trade-offs**

- Needs an architecture that can accommodate later capabilities.
- Integration, compatibility, and migration work recur across releases.
- Poorly chosen increment boundaries can leave early releases unusable.

**Choose it when** the product can be split into valuable slices and users
benefit from early delivery. Prioritize by value, dependency, and risk rather
than dividing work only by technical layer.

Agile Development
-----------------

Agile is a set of values and principles, not one prescribed sequence of
meetings or a single SDLC model. It favors frequent delivery, collaboration,
feedback, and adapting plans as new information appears. The `Agile Manifesto
<https://agilemanifesto.org/>`__ values people and interactions, working
software, customer collaboration, and responding to change. Its `principles
<https://agilemanifesto.org/principles>`__ also emphasize technical excellence
and a sustainable pace.

An Agile team still needs design, testing, documentation, and planning. It
chooses how much of each is useful for the product and revisits those choices
as it learns. XP and Scrum are two distinct approaches that can be combined:
XP concentrates on engineering practices, while Scrum provides a framework
for managing product work.

Extreme Programming (XP)
~~~~~~~~~~~~~~~~~~~~~~~~

XP develops software in short cycles with close feedback and disciplined
engineering practices. Its values include communication, simplicity,
feedback, courage, and respect. Common practices include:

- Small releases and planning with customer involvement.
- Pair programming and shared ownership of the code.
- Test-first development and automated tests.
- Continuous integration, refactoring, and simple design.
- A sustainable pace that lets the team maintain quality over time.

These practices reinforce one another: frequent integration exposes problems
quickly, while tests make small design changes safer. XP is useful when
requirements change and the team can get frequent feedback. It requires time
and discipline for collaborative work, tests, and refactoring; adopting only
the release cadence without the quality practices loses much of its benefit.

Scrum
~~~~~

Scrum is a lightweight framework for complex product work. The `official
Scrum Guide <https://scrumguides.org/scrum-guide.html>`__ defines a
self-managing Scrum Team with three accountabilities:

- **Product Owner:** maximizes product value and is accountable for the
  Product Backlog.
- **Scrum Master:** helps the team and organization understand Scrum and
  improve the team's effectiveness.
- **Developers:** create a usable Increment and adapt their plan toward the
  Sprint Goal.

A **Sprint** is a fixed-length event of one month or less. Within it, the team
uses Sprint Planning to set a goal and plan work, a 15-minute Daily Scrum for
Developers to inspect progress and adjust their plan, a Sprint Review to
inspect the outcome with stakeholders, and a Sprint Retrospective to plan
improvements. The Daily Scrum has no required three-question script. A Sprint
Review is a working discussion, not only a demonstration or release gate.

Scrum's artifacts are the **Product Backlog**, **Sprint Backlog**, and
**Increment**. Their respective commitments are the Product Goal, Sprint
Goal, and Definition of Done. An Increment must meet the Definition of Done
to count as completed work. It can be delivered before the Sprint ends.

Scrum is useful when a team needs frequent inspection of a changing product
direction. It depends on a clear product goal, empowered team, available
stakeholders, and the ability to finish usable work. Scrum does not itself
prescribe coding or testing practices; a team can apply XP practices within
Scrum.

Compare the Approaches
----------------------

.. list-table:: How the approaches organize work
   :header-rows: 1
   :widths: 17 23 23 23 23

   * - Question
     - Waterfall
     - V-model
     - Incremental
     - Agile approaches
   * - When is value delivered?
     - Usually after the main sequence of phases.
     - Usually after planned verification activities.
     - With each usable increment.
     - Frequently, when work is ready; cadence depends on the method.
   * - When is feedback used?
     - Mainly at phase reviews; earlier feedback can be planned.
     - Through reviews and paired test planning and results.
     - Between increments and during delivery.
     - Continuously or at frequent inspection points.
   * - What needs attention?
     - Late changes to approved requirements and design.
     - Traceability and the cost of late integration findings.
     - Increment boundaries, architecture, and repeated integration.
     - Stakeholder access, team autonomy, and sustained quality.

These are tendencies, not fixed risk or cost rankings. A project's outcome
depends on its execution, constraints, and feedback loops. Teams often mix
practices, such as formal requirements traceability with incremental delivery.

Choosing an Approach
--------------------

Ask these questions before selecting a model:

1. How stable are the requirements and acceptance criteria?
2. Can the product deliver a useful subset early?
3. How soon can users and stakeholders give meaningful feedback?
4. What evidence, approvals, or regulatory constraints are required?
5. Which technical risks need early prototypes or integration tests?
6. Can the team sustain the delivery and testing practices it chooses?

Use a staged model when the work is well understood and formal reviews are
central. Use the V-model's test pairings when traceability matters. Deliver
incrementally when users can benefit from partial releases. Apply Agile
principles when learning and adaptation are central, using XP for engineering
discipline and Scrum for product planning and inspection where they fit.

Related Topics
--------------

- :doc:`Build Real Projects <../programming/build_real_projects>`
- :doc:`Code Quality Warning Signs <../programming/code_quality_warning_signs>`
- :doc:`DevOps <../devops/index>`

References
----------

- `Manifesto for Agile Software Development <https://agilemanifesto.org/>`__
- `Principles behind the Agile Manifesto <https://agilemanifesto.org/principles>`__
- `The Scrum Guide <https://scrumguides.org/scrum-guide.html>`__
- `Agile Practice Guide, XP overview <https://www.agilealliance.org/wp-content/uploads/2021/02/AgilePracticeGuide.pdf>`__
