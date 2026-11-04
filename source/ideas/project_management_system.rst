.. _project-management-system:

Project Management and Client Portal Platform
=============================================

.. figure:: assets/project-management-system-architecture.svg
   :alt: Architectural diagram of a project management and client portal platform coordinating task boards, timesheet tracking, team resource capacity, client milestones, and billing.
   :align: center
   :width: 100%
   :class: topic-infographic

   A unified agency workspace links interactive task boards, live billable timesheets, team capacity planning, and client invoicing.

Overview
--------

A Project Management and Client Portal Platform coordinates the delivery
lifecycle of digital agencies, software consultancies, and engineering teams.
Rather than scattering project operations across isolated tools—using one tool for
Kanban boards, another for time tracking, a third for client support tickets, and
a fourth for client invoicing—a unified platform integrates task execution with
client collaboration, workforce capacity planning, and financial realization.

This project blueprint guides full-stack developers in building a professional
services and client work management platform. It exercises dual-audience
authorization (internal agency staff vs. external client portal users),
interactive task dependency modeling (Kanban and Gantt roadmaps), billable time
tracking, timesheet-to-invoice generation, and employee leave capacity planning.

Core System Architecture
------------------------

A production agency platform coordinates six interlocking domain modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Client Portal & Contracts**
     - Provide permission-isolated portals for external clients to review project
       roadmaps, approve milestone deliverables, and pay invoices.
     - ``Client``, ``ClientContact``, ``Contract``, ``MilestoneApproval``
   * - **Work Management & Boards**
     - Organize tasks into Kanban lanes, manage Gantt roadmaps with dependency
       constraints, and prioritize bug/issue queues.
     - ``Project``, ``Task``, ``TaskDependency``, ``Milestone``, ``BugReport``
   * - **Time Tracking & Timesheets**
     - Record live billable and non-billable hours via start/stop timers, enforce
       hourly rate matrices, and manage timesheet approval gates.
     - ``TimeEntry``, ``TimesheetApproval``, ``HourlyRateMatrix``
   * - **Finance & Invoicing**
     - Convert approved timesheets into itemized Time-and-Materials (T&M) or
       fixed-fee invoices, track due dates, and record payments.
     - ``Estimate``, ``Invoice``, ``InvoiceItem``, ``Payment``, ``CreditNote``
   * - **Team Capacity & HR**
     - Balance weekly team workloads, detect overbooked engineers, manage annual
       and sick leave requests, and record daily shift attendance.
     - ``Employee``, ``Department``, ``WorkloadCapacity``, ``LeaveRequest``
   * - **Tickets & Collaboration**
     - Manage client support tickets with SLA priorities, host project-level
       discussion threads, and maintain team knowledge runbooks.
     - ``Ticket``, ``DiscussionThread``, ``NoticeBoardItem``, ``FileAttachment``

Client Portal and Scoped Authorization
--------------------------------------

The platform enforces a strict separation between internal staff and external
client stakeholders:

- **Client Scoped Access**: When an external client signs in, the API restricts
  queries to projects and milestones explicitly associated with their company.
- **Client-Visible Flags**: Individual tasks, discussions, and file attachments
  carry an ``is_client_visible`` boolean flag. Internal developer debates,
  raw logs, and preliminary QA notes remain hidden from client views.
- **Milestone Approvals**: Clients review submitted project deliverables directly
  in the portal, providing digital sign-offs that trigger automated milestone
  invoice generation.

Work Management, Task Boards, and Gantt Roadmaps
------------------------------------------------

Tasks represent the atomic unit of project work:

- **Kanban Board Lanes**: Default lanes include *Backlog*, *Active / In Progress*,
  *Review / QA*, and *Done*. Drag-and-drop actions trigger real-time WebSocket
  broadcasts to all active team members.
- **Task Hierarchy**: Milestones contain parent tasks, which contain subtasks and
  checklist items.
- **Gantt Dependencies**: Tasks support finish-to-start (FS) and start-to-start (SS)
  dependency links. If a prerequisite task is delayed, downstream dependent tasks
  automatically adjust their scheduled start dates on the interactive roadmap.
- **Bug & Defect Tracker**: Dedicated defect records capture severity
  (*Critical*, *Major*, *Minor*), browser/OS environments, and resolution states.

Live Time Tracking and Billable Timesheets
------------------------------------------

Agency profitability depends on accurate billable hour capture:

- **Global Timer Widget**: Team members control a persistent start/pause/stop
  clock widget from any screen in the application, logging elapsed seconds
  against active project tasks.
- **Rate Matrix Hierarchy**: The system resolves billable hourly rates using a
  three-tier fallback policy:

  1. Task-specific custom rate (highest precedence);
  2. Project-level contract rate;
  3. Employee default hourly rate (fallback).

- **Two-Stage Timesheet Approval**:

  1. Team members review their weekly timesheets and submit them for sign-off.
  2. Project managers verify logged hours against task outcomes and approve the
     timesheet, locking it against further employee edits.
  3. Approved billable hours become available for client invoice generation.

Automated Invoicing and Financial Reconciliation
------------------------------------------------

The finance engine supports two standard billing models:

1. **Time-and-Materials (T&M) Billing**:

   - The billing engine queries all approved, unbilled timesheets for a given
     project and date range.
   - Automatically generates an itemized invoice grouping hours by task or
     developer role, updating each timesheet's ``is_invoiced`` flag to ``true``.

2. **Fixed-Price Milestone Billing**:

   - Invoices are generated automatically when a client formally signs off on a
     contract milestone.

Invoices link with payment processors (Stripe, PayPal, manual wire), send automated
payment reminder emails, and calculate overdue aging brackets (30, 60, 90+ days).

Workforce Capacity and Leave Management
---------------------------------------

Ensuring sustainable project delivery requires tracking resource availability:

- **Capacity Planner**: Calculates weekly workload by summing assigned task
  estimated hours against each engineer's contracted capacity (e.g., 40 hours/week).
  Engineers assigned over 100% capacity are highlighted with red overbooking flags.
- **Leave Request Workflows**: Employees submit leave requests (Annual Vacation,
  Sick Leave, Unpaid Leave). Approved leaves automatically blackout days on the
  project Gantt calendar and decrement the employee's available workload capacity.
- **Today's Attendance**: Dashboard widgets display real-time daily attendance
  counters (e.g., *14/15 Clocked In, 1 on Approved Leave*).

Domain Data Model
-----------------

Below is a relational schema representing the core project management and
client billing tables:

.. code-block:: sql

   -- Clients and External Contacts
   CREATE TABLE clients (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_name VARCHAR(120) NOT NULL,
       website VARCHAR(150),
       billing_email VARCHAR(120) NOT NULL,
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   CREATE TABLE client_contacts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       email VARCHAR(120) UNIQUE NOT NULL,
       is_primary BOOLEAN NOT NULL DEFAULT FALSE
   );

   -- Projects and Milestones
   CREATE TABLE projects (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id) ON DELETE RESTRICT,
       name VARCHAR(150) NOT NULL,
       billing_type VARCHAR(20) NOT NULL, -- 'TIME_AND_MATERIALS', 'FIXED_PRICE'
       hourly_rate NUMERIC(10, 2),
       total_budget NUMERIC(12, 2),
       start_date DATE NOT NULL,
       deadline DATE,
       status VARCHAR(25) NOT NULL DEFAULT 'IN_PROGRESS' -- 'IN_PROGRESS', 'ON_HOLD', 'COMPLETED'
   );

   CREATE TABLE project_milestones (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
       title VARCHAR(150) NOT NULL,
       due_date DATE NOT NULL,
       amount NUMERIC(10, 2),
       is_approved_by_client BOOLEAN NOT NULL DEFAULT FALSE,
       approved_at TIMESTAMPTZ
   );

   -- Tasks and Dependencies
   CREATE TABLE tasks (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
       milestone_id UUID REFERENCES project_milestones(id),
       title VARCHAR(180) NOT NULL,
       description TEXT,
       priority VARCHAR(15) NOT NULL DEFAULT 'MEDIUM', -- 'LOW', 'MEDIUM', 'HIGH', 'URGENT'
       status VARCHAR(20) NOT NULL DEFAULT 'BACKLOG', -- 'BACKLOG', 'ACTIVE', 'REVIEW', 'DONE'
       assigned_employee_id UUID REFERENCES employees(id),
       estimated_hours NUMERIC(5, 2),
       due_date DATE,
       is_client_visible BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   CREATE TABLE task_dependencies (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
       prerequisite_task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
       dependency_type VARCHAR(5) NOT NULL DEFAULT 'FS', -- 'FS' (Finish-to-Start), 'SS' (Start-to-Start)
       UNIQUE (task_id, prerequisite_task_id)
   );

   -- Time Entries and Timesheets
   CREATE TABLE time_entries (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
       employee_id UUID NOT NULL REFERENCES employees(id),
       started_at TIMESTAMPTZ NOT NULL,
       ended_at TIMESTAMPTZ,
       duration_seconds INT NOT NULL DEFAULT 0,
       is_billable BOOLEAN NOT NULL DEFAULT TRUE,
       hourly_rate NUMERIC(10, 2) NOT NULL,
       is_approved BOOLEAN NOT NULL DEFAULT FALSE,
       is_invoiced BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Invoices and Payments
   CREATE TABLE invoices (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_number VARCHAR(30) UNIQUE NOT NULL,
       client_id UUID NOT NULL REFERENCES clients(id) ON DELETE RESTRICT,
       project_id UUID REFERENCES projects(id),
       issue_date DATE NOT NULL,
       due_date DATE NOT NULL,
       subtotal NUMERIC(10, 2) NOT NULL,
       tax_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       total_amount NUMERIC(10, 2) NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'DUE', -- 'DRAFT', 'DUE', 'PAID', 'OVERDUE'
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

REST API Design
---------------

Core endpoints for managing tasks, timers, client approvals, and invoicing:

.. list-table:: Primary API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Pattern
     - Action & Business Validation
   * - ``GET``
     - ``/api/v1/projects/{id}/board``
     - Retrieve Kanban board tasks grouped by status lanes.
   * - ``POST``
     - ``/api/v1/timer/start``
     - Start live timer for a task; halts any other active timer for user.
   * - ``POST``
     - ``/api/v1/timer/stop``
     - Stop live timer, compute duration, and persist billable time entry.
   * - ``POST``
     - ``/api/v1/timesheets/submit``
     - Submit weekly time entries for manager approval.
   * - ``POST``
     - ``/api/v1/invoices/generate-from-time``
     - Convert unbilled approved time entries into an itemized client invoice.
   * - ``POST``
     - ``/api/v1/milestones/{id}/approve``
     - Client digital approval of completed milestone deliverables.
   * - ``GET``
     - ``/api/v1/capacity/workload``
     - Calculate team capacity distribution and highlight overbooked staff.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Core Project Workspace and Kanban
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Client directory and project creation with team assignments.
2. Drag-and-drop Kanban task boards with status lane updates.
3. Start/stop live time logging against active tasks.
4. Basic manual client invoice creation and payment status tracking.

Stage 2: Client Portal and Automated Invoicing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Authenticated client portal login with role-scoped project visibility.
2. Client milestone review gates and digital sign-off workflows.
3. Two-stage timesheet approval (employee submission &rarr; manager sign-off).
4. Automated timesheet-to-invoice conversion engine.

Stage 3: Enterprise Capacity, Roadmaps, and Support
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Gantt chart roadmap visualization with finish-to-start dependency constraints.
2. Resource capacity planning and workload overbooking detection.
3. Employee leave management (annual, sick, unpaid) with calendar integration.
4. Client and internal support ticketing queue with SLA priorities.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a project management implementation, test these critical
operational constraints:

1. **Client Tenant Data Isolation**:
   Verify that client portal API endpoints strictly enforce organization-level
   scoping so that Client A cannot access tasks, files, or invoices belonging to
   Client B, even if the resource UUID is known.
2. **Concurrent Live Timer Guards**:
   Ensure an employee cannot have multiple active running timers simultaneously;
   starting a timer on Task B must automatically stop and persist any active
   timer running on Task A.
3. **Timesheet Double-Invoicing Prevention**:
   Verify that the timesheet-to-invoice generation engine uses atomic database
   updates (``UPDATE time_entries SET is_invoiced = TRUE WHERE ...``) to prevent
   the same hours from being billed across multiple invoices.
4. **Gantt Circular Dependency Detection**:
   Implement cycle detection (e.g., using Tarjan's or Kahn's topological sort)
   to reject circular task dependencies (e.g., Task A depends on Task B, which
   depends on Task A).

Related Topics
--------------

- :doc:`full_stack_projects`: Practice projects categorized by engineering difficulty.
- :doc:`freelance_marketplace_portal`: Escrow contracts, proposals, and two-sided talent portals.
- :doc:`enterprise_resource_planning_system`: Enterprise ERP architecture, payroll, and general ledgers.
- :doc:`../dsa/hidden_data_structures_in_everyday_software`: DAGs and topological sorting in build systems and schedulers.
- :doc:`../backend/rest_api_design_patterns`: API design best practices, idempotency, and error formatting.
- :doc:`../software_testing/user_acceptance_testing`: User acceptance test design for agency client portals.
