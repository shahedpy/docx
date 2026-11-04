.. _enterprise-resource-planning-system:

Enterprise Resource Planning (ERP) System
=========================================

.. figure:: assets/erp-system-architecture.svg
   :alt: Architectural diagram of a modular Enterprise Resource Planning (ERP) system unifying human capital management, project delivery, CRM sales pipelines, inventory assets, and double-entry general ledgers.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise ERP synchronizes cross-departmental operations, workforce payroll, project delivery, and double-entry financial accounting.

Overview
--------

An Enterprise Resource Planning (ERP) platform functions as the central
operational nervous system of an organization. Rather than maintaining disparate,
isolated software silos for human resources, project execution, sales pipelines,
warehouse inventory, and financial accounting, an ERP provides a unified data
model, automated cross-departmental business workflows, and double-entry financial
reconciliation.

This project blueprint guides full-stack software architects and engineers in
building a modular enterprise resource planning platform. It exercises complex
relational modeling, cross-module event choreography, strict transaction
boundaries, double-entry general ledger integrity, and role-based access control
(RBAC).

Core System Architecture
------------------------

A complete ERP coordinates six primary business pillars:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Human Capital (HRM)**
     - Administer staff profiles, department hierarchies, daily punch attendance,
       recruitment pipelines, and performance appraisals.
     - ``Employee``, ``Department``, ``AttendanceRecord``, ``JobOpening``
   * - **Payroll & Staff Loans**
     - Calculate monthly salaries from attendance days and billable timesheets,
       manage tax withholdings, and disburse staff loans with auto-deductions.
     - ``SalaryStructure``, ``PayrollRun``, ``EmployeeLoan``, ``Payslip``
   * - **CRM & Sales Pipeline**
     - Track leads, manage opportunity deal stages, generate sales estimates,
       and manage client accounts and contacts.
     - ``Lead``, ``Opportunity``, ``Client``, ``Quotation``, ``Contract``
   * - **Project & Issue Delivery**
     - Direct project milestones, task delegation, Gantt scheduling, bug triage,
       and billable timesheets feeding client billing.
     - ``Project``, ``Task``, ``BugReport``, ``Timesheet``, ``Milestone``
   * - **Inventory & Fixed Assets**
     - Maintain multi-warehouse stock levels, reorder alerts, purchase orders,
       and office asset depreciation schedules.
     - ``Item``, ``StockMovement``, ``PurchaseOrder``, ``FixedAsset``
   * - **Financial Accounting (GL)**
     - Enforce double-entry bookkeeping, chart of accounts, AR invoices,
       AP vendor bills, tax rules, and real-time financial statements.
     - ``Account``, ``JournalEntry``, ``JournalLine``, ``Invoice``, ``Payment``

Human Capital Management and Payroll
------------------------------------

The workforce module models employee lifecycles and attendance:

- **Department & Hierarchy**: Organizations model trees of departments (e.g.,
  *Engineering*, *Sales*, *Operations*, *Finance*) with managerial reporting lines.
- **Attendance & Shift Schedules**:

  - Staff clock in and out daily via the web portal or biometric device webhooks.
  - The system computes regular hours, overtime hours, and unexcused absences
    against designated shift calendars.

- **Automated Payroll Engine**:

  - Calculates net compensation by combining base salary, attendance proration,
    logged project overtime, tax brackets, and health insurance deductions.
  - Automatically deducts monthly installments for active employee loans or
    salary advances.
  - Automatically posts a balanced payroll journal entry to the General Ledger
    crediting the payroll bank account and debiting salary expense accounts.

Professional Services Automation and Project Delivery
-----------------------------------------------------

For service and technology enterprises, projects bridge operations with finance:

- **Milestones & Task Trees**: Projects group tasks with explicit dependency
  chains, assigned team members, estimated hours, and due dates.
- **Bug & Issue Triage**: Dedicated defect tracker tracking severity (*Critical*,
  *Major*, *Minor*), reproduction steps, and resolution states.
- **Billable Timesheets**:

  - Team members log hours against assigned project tasks.
  - Timesheets marked as billable automatically flow into client Accounts
    Receivable (AR) invoice drafts upon project manager approval.
- **Overdue Monitoring**: The dashboard tracks overdue projects, overdue tasks,
  and unconfirmed bugs with visual SLA flags.

CRM Pipeline and Sales Operations
---------------------------------

The CRM module manages the customer acquisition lifecycle:

1. **Lead Ingestion**: Captures inbound inquiries with lead scoring.
2. **Opportunity Stages**: Moves qualified prospects through structured stages:
   *Prospecting* &rarr; *Needs Analysis* &rarr; *Proposal/Quote* &rarr;
   *Negotiation* &rarr; *Closed Won* / *Closed Lost*.
3. **Quotation to Project Conversion**: When an opportunity transitions to
   *Closed Won*, the system automatically:
   - Converts the quotation into an active client contract;
   - Provisions a new delivery project with corresponding milestone baselines; and
   - Generates an advance deposit invoice in the Accounts Receivable ledger.

Supply Chain and Fixed Asset Management
---------------------------------------

The enterprise physical resource layer:

- **Inventory Stock**: Tracks stock keeping units (SKUs), reorder threshold
  levels, warehouse bins, and supplier purchase orders.
- **Office Fixed Assets**: Catalogs company capital hardware (laptops, servers,
  office furniture, company vehicles) assigned to specific employees or rooms.
- **Depreciation Engine**: Runs monthly depreciation calculations using either
  the **Straight-Line** method:

.. math::

   \text{Monthly Depreciation} = \frac{\text{Historical Cost} - \text{Salvage Value}}{\text{Useful Life (Years)} \times 12}

or the **Declining Balance** method, posting automated journal entries debiting
Depreciation Expense and crediting Accumulated Depreciation.

Double-Entry General Ledger and Financial Statements
----------------------------------------------------

At the foundation of any ERP is the **General Ledger (GL)**. The system enforces
mathematical consistency across all accounting transactions:

.. math::

   \sum \text{Debit Amounts} = \sum \text{Credit Amounts}

Key financial pillars:

- **Chart of Accounts (COA)**: Standardized five-digit numbered account
  hierarchy:
  - ``10000 - 19999``: Assets (Cash, Accounts Receivable, Inventory, Equipment)
  - ``20000 - 29999``: Liabilities (Accounts Payable, Accrued Payroll, Loans)
  - ``30000 - 39999``: Equity (Owner Capital, Retained Earnings)
  - ``40000 - 49999``: Operating Revenues (Sales, Service Fees)
  - ``50000 - 59999``: Operating Expenses (Salaries, Rent, Utilities, Depreciation)
- **Accounts Receivable (AR)**: Client invoices, partial payment capture, overdue
  aging reports, and bad debt write-offs.
- **Accounts Payable (AP)**: Supplier purchase bills, three-way matching against
  Goods Received Notes (GRN), and payment disbursement.
- **Financial Statements**: Real-time generation of the **Balance Sheet**,
  **Profit and Loss (Income Statement)**, and **Trial Balance**.

Domain Data Model
-----------------

Below is a relational schema representing the core ERP tables and constraints:

.. code-block:: sql

   -- Departments and Employees
   CREATE TABLE departments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(60) UNIQUE NOT NULL,
       manager_id UUID
   );

   CREATE TABLE employees (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       department_id UUID NOT NULL REFERENCES departments(id),
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       email VARCHAR(120) UNIQUE NOT NULL,
       monthly_base_salary NUMERIC(12, 2) NOT NULL,
       join_date DATE NOT NULL,
       is_active BOOLEAN NOT NULL DEFAULT TRUE
   );

   -- Attendance Logs
   CREATE TABLE attendance_records (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       employee_id UUID NOT NULL REFERENCES employees(id) ON DELETE CASCADE,
       record_date DATE NOT NULL,
       clock_in TIMESTAMPTZ NOT NULL,
       clock_out TIMESTAMPTZ,
       total_hours NUMERIC(4, 2),
       UNIQUE (employee_id, record_date)
   );

   -- Clients and CRM
   CREATE TABLE clients (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_name VARCHAR(120) NOT NULL,
       primary_contact VARCHAR(100) NOT NULL,
       email VARCHAR(120) NOT NULL,
       phone VARCHAR(25),
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   CREATE TABLE opportunities (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id),
       title VARCHAR(150) NOT NULL,
       estimated_value NUMERIC(12, 2) NOT NULL,
       stage VARCHAR(30) NOT NULL DEFAULT 'PROSPECTING', -- 'PROSPECTING', 'PROPOSAL', 'WON', 'LOST'
       expected_close_date DATE NOT NULL
   );

   -- Projects and Timesheets
   CREATE TABLE projects (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id),
       opportunity_id UUID REFERENCES opportunities(id),
       name VARCHAR(150) NOT NULL,
       status VARCHAR(25) NOT NULL DEFAULT 'IN_PROGRESS', -- 'IN_PROGRESS', 'COMPLETED', 'ON_HOLD'
       budget NUMERIC(12, 2) NOT NULL,
       start_date DATE NOT NULL,
       deadline DATE NOT NULL
   );

   CREATE TABLE timesheets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
       employee_id UUID NOT NULL REFERENCES employees(id),
       work_date DATE NOT NULL,
       hours_spent NUMERIC(4, 2) NOT NULL CHECK (hours_spent > 0),
       is_billable BOOLEAN NOT NULL DEFAULT TRUE,
       is_invoiced BOOLEAN NOT NULL DEFAULT FALSE
   );

   -- Double-Entry General Ledger
   CREATE TABLE chart_of_accounts (
       code INT PRIMARY KEY, -- e.g. 10100 for Cash, 40100 for Sales Revenue
       name VARCHAR(100) NOT NULL,
       account_type VARCHAR(20) NOT NULL -- 'ASSET', 'LIABILITY', 'EQUITY', 'REVENUE', 'EXPENSE'
   );

   CREATE TABLE journal_entries (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       entry_number VARCHAR(30) UNIQUE NOT NULL,
       entry_date DATE NOT NULL,
       reference_type VARCHAR(30), -- 'INVOICE', 'PAYROLL', 'PAYMENT', 'MANUAL'
       reference_id UUID,
       description TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   CREATE TABLE journal_lines (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       entry_id UUID NOT NULL REFERENCES journal_entries(id) ON DELETE CASCADE,
       account_code INT NOT NULL REFERENCES chart_of_accounts(code),
       debit NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       credit NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       CHECK (debit >= 0 AND credit >= 0),
       CHECK (debit > 0 OR credit > 0)
   );

   -- Corporate Goals & OKR Tracking
   CREATE TABLE corporate_goals (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       target_month DATE NOT NULL, -- e.g. '2024-11-01'
       category VARCHAR(50) NOT NULL, -- 'REVENUE', 'INVOICE', 'LEADS', 'PROJECTS', 'BUGS'
       target_value NUMERIC(12, 2) NOT NULL,
       achieved_value NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       is_completed BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
       CONSTRAINT unique_month_category UNIQUE (target_month, category)
   );

Executive Operational Risk and Milestone SLA Monitoring
-------------------------------------------------------

A production ERP synthesizes operational risk signals into a centralized executive dashboard,
allowing leadership to detect delivery bottlenecks, cash flow delays, and quality risks before
they impact business solvency:

- **Cross-Departmental Overdue SLA Filter Bar**:
  The platform maintains real-time breach counters across all operational subsystems:

  - *Overdue Projects*: Projects where ``CURRENT_DATE > deadline`` with open milestone deliverables;
  - *Overdue Tasks & Bugs*: Tickets exceeding designated SLA resolution timeframes or sprint cutoffs;
  - *Overdue Invoices*: Accounts Receivable items past payment terms (e.g. Net 30/60);
  - *Expired Estimates*: Commercial quotations that have surpassed validity windows without client sign-off;
  - *Overdue Opportunities*: Sales leads that have lingered in pipeline stages past target close dates.

- **Corporate Goal Tracking (Target vs. Actual Realization)**:
  Enterprises evaluate performance through monthly Management by Objectives (MBO) and OKRs:

  - *Revenue Targets*: Comparing target invoiced revenue vs. actual client collections;
  - *Sales Velocity Goals*: Monitoring target leads generated, meetings held, and deals won;
  - *Delivery Throughput*: Tracking completed projects, resolved bugs, and on-time task delivery rates.

- **Daily Cashflow Velocity vs. Annual Profitability**:
  The financial cockpit displays two synchronized temporal layers:

  - *Daily Pulse*: Real-time widgets tracking ``Income Today``, ``Expense Today``, ``Invoice Today``, and ``Payment Today``;
  - *Year-to-Date (YTD) Trends*: Visual trendlines comparing annualized income against operating expenses to compute net profit margins.

- **Universal Navbar Biometric & Web Clock-In**:
  A global attendance trigger integrated into the top navigation bar enables all authorized staff
  to register clock-in and clock-out punches from any ERP screen without disrupting their current workflow.

Inter-Module Event Choreography
-------------------------------

An ERP relies on domain events to decouple modules while maintaining strict
eventual and transactional consistency:

.. code-block:: text

   [Timesheet Approved] ──────> Triggers Overtime in Payroll Engine
                        └──────> Accumulates Unbilled AR in Client Invoicing

   [Opportunity Won]    ──────> Automatically Provisions New Project
                        └──────> Generates Retainer Invoice in General Ledger

   [Payroll Run Finalized] ────> Posts Balanced Debit (Expense) & Credit (Bank) to GL

   [Asset Purchased]    ──────> Records Fixed Asset and Registers Depreciation Schedule

REST API Design
---------------

Core endpoints for managing cross-departmental operations:

.. list-table:: Primary API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Pattern
     - Action & Validation
   * - ``POST``
     - ``/api/v1/attendance/punch``
     - Clock in/out with timestamp and geolocation/IP verification.
   * - ``POST``
     - ``/api/v1/payroll/calculate``
     - Compute payroll draft from attendance and loan deductions.
   * - ``POST``
     - ``/api/v1/payroll/post-to-gl``
     - Finalize payroll and post double-entry salary journals to GL.
   * - ``POST``
     - ``/api/v1/opportunities/{id}/convert``
     - Convert won opportunity into project and generate retainer invoice.
   * - ``POST``
     - ``/api/v1/timesheets``
     - Record billable/non-billable hours against project tasks.
   * - ``POST``
     - ``/api/v1/gl/journal-entries``
     - Post manual or automated journal entry with balance enforcement.
   * - ``GET``
     - ``/api/v1/finance/overview``
     - Query aggregated income, expenses, and net profit for the dashboard.
   * - ``GET``
     - ``/api/v1/dashboard/risk-overview``
     - Query overdue counters across projects, tasks, invoices, estimates, and bugs.
   * - ``GET``
     - ``/api/v1/goals/monthly-report``
     - Fetch corporate goal targets vs actual realization metrics for a selected month.

Implementation Stages
---------------------

To construct this enterprise platform efficiently, build across three
progressive vertical slices:

Stage 1: Financial Core and CRM Foundation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. General Ledger chart of accounts with strict double-entry balance validation.
2. Client registry and basic sales pipeline (Leads, Opportunities, Quotations).
3. Accounts Receivable (AR) invoicing and payment receipt logging.
4. Executive financial overview dashboard (Income, Expense, Net Profit).

Stage 2: Professional Services and Workforce
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Project, milestone, task, and bug tracking modules.
2. Billable timesheet submission and approval workflow.
3. Employee directory, department hierarchy, and daily clock-in/out attendance.
4. Auto-converting approved timesheet hours into draft client invoices.

Stage 3: Advanced Payroll, Assets, and Inventory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Automated payroll generation calculating attendance, overtime, and loan deductions.
2. Office fixed asset registry with automated straight-line depreciation posting.
3. Multi-warehouse stock tracking, SKU variants, and purchase orders.
4. Role-based security boundaries (HR, Project Lead, Sales, Accountant, Super Admin).

Verification and Financial Auditing Edge Cases
----------------------------------------------

When validating an ERP implementation, test these mission-critical constraints:

1. **Double-Entry Ledger Balancing Guard**:
   Enforce database-level transaction validation ensuring that every journal
   entry satisfies:

   .. code-block:: sql

      SELECT SUM(debit) = SUM(credit) FROM journal_lines WHERE entry_id = :entry_id;

   Reject the transaction atomically if debits do not equal credits.
2. **Payroll Duplicate Run Prevention**:
   Verify that payroll calculations are idempotent; running the payroll engine
   twice for the same month and department must not generate duplicate payslips
   or double-post salary liabilities.
3. **Immutable Auditing of Posted Books**:
   Once a financial period (month-end or year-end) is closed, lock all journal
   entries from editing or deletion. Corrections must strictly be posted as
   reversing journal entries.
4. **Timesheet Double-Invoicing Guard**:
   Verify that timesheet records carry an ``is_invoiced`` boolean flag updated
   atomically during AR invoice generation to prevent billing a client twice
   for the same developer hours.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice projects categorized by engineering difficulty.
- :doc:`freelance_marketplace_portal`: Multi-tenant contracts, proposals, and milestone escrow.
- :doc:`garage_management_system`: Workshop job cards, parts stock, and split-tax billing.
- :doc:`../system_analysis_and_design/system_design`: Service architecture, boundaries, and scalability patterns.
- :doc:`../system_analysis_and_design/event_driven_systems`: Event-driven messaging, sagas, and domain event workflows.
- :doc:`../backend/django/model_base`: Reusable base models with atomic version checks and soft-deletion policies.
