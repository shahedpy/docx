.. _human-resource-management-system:

Human Resource Management System (HRMS) and Workforce Platform
===============================================================

.. figure:: assets/human-resource-management-architecture.svg
   :alt: Architectural diagram of a human resource management system illustrating organizational structures, biometric time tracking, automated payroll calculations, leave accruals, and recruitment pipelines.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise HRMS platform unifies multi-company organization hierarchies, biometric time tracking, attendance-driven payroll calculations, multi-tier leave approval chains, and recruitment applicant tracking.

Overview
--------

A Human Resource Management System (HRMS / HRIS) and Workforce Platform coordinates the complete
employee lifecycle across modern enterprises—from talent acquisition and onboarding to shift
rostering, biometric attendance, leave management, statutory payroll processing, performance
reviews, and offboarding. While an enterprise ERP oversees general ledgers and supply chains,
an HRMS serves as the authoritative source of truth for human capital, compliance, and labor
regulations.

Building an enterprise workforce operating system requires solving demanding structural and
regulatory engineering challenges:

- **Multi-Entity Organizational Hierarchy**: Modeling complex corporate parent-child structures,
  geographical office locations, departmental divisions, reporting lines (manager-to-subordinate
  hierarchies), and granular job designations.
- **Biometric Attendance and Shift Rostering**: Ingesting real-time edge device punches (RFID,
  fingerprint turnstiles, geofenced mobile clock-ins), calculating late arrivals, early exits,
  overtime tiers, and break durations.
- **Attendance-Driven Payroll Engine**: Computing gross-to-net payroll runs that reconcile
  hourly and salaried compensation, taxable allowances, statutory deductions (income tax
  withholding, pension plans, national health insurance), and unpaid absence penalties.
- **Multi-Tier Leave Management (PTO)**: Administering complex annual leave accruals, carry-over
  limits, holiday calendars, and hierarchical approval workflows that automatically update
  attendance rosters upon sign-off.
- **Recruitment & Applicant Tracking System (ATS)**: Managing open job vacancies, tracking
  candidates across recruitment funnel stages, and executing 1-click conversions from hired
  applicants to active employee dossiers.
- **Employee Self-Service (ESS)**: Providing permission-isolated portals where employees review
  timesheets, request time off, download encrypted PDF payslips, and access internal company
  directories.

This blueprint guides software engineers in architecting a high-reliability workforce platform
that balances stringent data privacy (GDPR, HIPAA, SOC 2) with automated monthly payroll execution.

Core System Architecture
------------------------

A production HRMS platform coordinates six core domain subsystems:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Organization & Workforce**
     - Maintain multi-company structures, departments, designations, employee dossiers,
       statutory documents, emergency contacts, and reporting lines.
     - ``Company``, ``Department``, ``Designation``, ``Employee``, ``EmploymentContract``
   * - **Time & Attendance**
     - Ingest biometric gate swipes, enforce shift rosters, compute tardiness, early departures,
       and calculate normal vs. holiday overtime.
     - ``ShiftPolicy``, ``AttendancePunch``, ``Timesheet``, ``OvertimeRecord``
   * - **Leave & PTO Management**
     - Calculate monthly leave balance accruals, enforce carry-over rules, administer multi-tier
       approval chains, and sync with attendance.
     - ``LeaveType``, ``LeaveAllocation``, ``LeaveRequest``, ``HolidayCalendar``
   * - **Payroll & Compensation**
     - Compute monthly salaries, calculate statutory tax withholding, pension contributions,
       generate PDF payslips, and export bank payment batches (BACS, SEPA, NACHA).
     - ``SalaryStructure``, ``PayrollRun``, ``Payslip``, ``TaxDeduction``, ``BankBatchFile``
   * - **Recruitment & ATS**
     - Post job openings, collect candidate resumes, coordinate interview rounds, track
       recruitment pipelines, and execute 1-click candidate onboarding.
     - ``JobOpening``, ``Applicant``, ``InterviewSchedule``, ``OfferLetter``
   * - **Performance & Training**
     - Conduct periodic 360-degree appraisals, track OKR/KPI targets, schedule corporate training
       modules, and record professional certifications.
     - ``AppraisalPeriod``, ``GoalTarget``, ``PerformanceReview``, ``TrainingCourse``

Attendance Tracking, Shift Policies, and Overtime Calculations
--------------------------------------------------------------

Accurate payroll depends fundamentally on rigorous attendance telemetry:

.. list-table:: Attendance State Mechanics and Exceptions
   :header-rows: 1
   :widths: 20 40 40

   * - Metric / Rule
     - Business Policy & Thresholds
     - Algorithmic Calculation
   * - **Grace Period**
     - A 15-minute buffer past shift start time (e.g., 09:00 to 09:15).
     - Punches within grace period are marked ``ON_TIME``. Punches past 09:15 calculate
       ``late_minutes = clock_in - shift_start``.
   * - **Half-Day vs. Absent**
     - Shift requires minimum 8 hours total duration.
     - Total work < 4 hours triggers ``ABSENT``. Total work between 4 and 6 hours triggers
       ``HALF_DAY``.
   * - **Standard Overtime (1.5x)**
     - Work performed beyond standard shift hours on normal business days.
     - Overtime hours are calculated as ``MAX(0, total_work_hours - shift_standard_hours)``
       at 1.5x hourly rate.
   * - **Holiday Overtime (2.0x)**
     - Work performed on weekends or declared institutional public holidays.
     - Entire duration logged as premium overtime at 2.0x hourly base rate.

Biometric Punch Ingestion Pipeline
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Physical turnstiles and fingerprint scanners at company facilities post ingress telemetry:

.. code-block:: text

   POST /api/v1/telemetry/punch
   {
     "device_id": "BIO_GATE_01",
     "biometric_uid": "EMP_8921",
     "punch_type": "CLOCK_IN",
     "timestamp": "2024-11-02T08:58:22Z"
   }

1. The API gateway verifies device cryptographic signatures and resolves the UID to the employee.
2. A Redis idempotency lock (``SETNX punch:EMP_8921:2024-11-02:CLOCK_IN 1 EX 300``) prevents
   duplicate rapid-fire swipes.
3. An asynchronous worker appends the punch to PostgreSQL, recalculating daily work, rest,
   late, and overtime duration.

Automated Payroll Engine and Statutory Deductions
-------------------------------------------------

The payroll engine executes monthly batch calculations that transform raw attendance records
into verified net disbursements:

.. math::

   \text{Net Salary} = (\text{Base Pay} + \text{Allowances} + \text{Overtime}) - (\text{Tax Withholding} + \text{Pension} + \text{Unpaid Absences})

Where:

- **Base Pay**: The contracted monthly or hourly compensation.
- **Allowances**: Taxable or non-taxable additions (Housing, Transport, Medical, Performance Bonus).
- **Overtime Compensation**: Total calculated overtime hours multiplied by contracted overtime multipliers.
- **Tax Withholding (PAYE / Federal Tax)**: Progressive bracket tax calculations based on employee tax codes.
- **Statutory Deductions**: Social security, pension contributions, and healthcare plans.
- **Absence Penalties**: Unexcused absences deduct daily rate :math:`\frac{\text{Base Pay}}{\text{Working Days in Month}}`.

Bank Direct Deposit Exports
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once an HR executive finalizes and signs off a payroll run, the system exports direct deposit
payment files configured for regional banking rails:

- **BACS (United Kingdom)**: Standard 18-byte fixed-width format with Sort Code and Account Number.
- **SEPA (European Union)**: ISO 20022 XML (``pain.001.001.03``) credit transfer files.
- **NACHA (United States)**: ACH 94-character fixed-record format for automated clearing house disbursement.

Multi-Tier Leave Accrual and Approval Workflow
----------------------------------------------

Leave administration coordinates employee entitlement with team coverage:

- **Monthly Accrual Calculation**:
  On the 1st of every month, an automated cron job credits active employees with accrued paid
  time off (e.g., 1.75 days per month for a standard 21-day annual allowance).
- **Hierarchical Approval State Machine**:

  .. code-block:: text

     Applied ──> Department Manager Approval ──> HR Operations Sign-Off ──> Granted
        │                     │                                  │
        └──> Rejected         └──> Rejected                      └──> Rejected

- **Automatic Attendance Synchronization**:
  When a leave request reaches ``GRANTED`` status, the leave worker inserts placeholder
  records in the attendance table for those dates, marking the employee as ``ON_LEAVE``
  to prevent automated absence penalties during monthly payroll runs.

Recruitment ATS and 1-Click Employee Onboarding
-----------------------------------------------

The recruitment module streamlines talent acquisition:

- **Job Opening Pipeline**: Vacancies transition through candidate stages:
  ``APPLIED → SCREENED → INTERVIEW_SCHEDULED → OFFER_EXTENDED → HIRED``.
- **1-Click Candidate Onboarding**: When a candidate signs an electronic offer letter, clicking
  **Convert to Employee** initiates an atomic transaction:
  - Spawns the active ``employees`` record with auto-generated Employee Code;
  - Links bank account details, national insurance / tax codes, and emergency contacts;
  - Assigns department, manager reporting hierarchy, and salary structure;
  - Creates login credentials for the Employee Self-Service (ESS) portal.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the HRMS domain:

.. code-block:: sql

   -- Multi-Company Corporate Entities and Branches
   CREATE TABLE companies (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL UNIQUE,
       registration_number VARCHAR(50) NOT NULL UNIQUE,
       country VARCHAR(60) NOT NULL,
       currency VARCHAR(3) NOT NULL DEFAULT 'GBP',
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Departments within Companies
   CREATE TABLE departments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_id UUID NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
       name VARCHAR(100) NOT NULL,
       department_head_id UUID, -- self-referencing to employees
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_dept_per_company UNIQUE (company_id, name)
   );

   -- Job Designations and Roles
   CREATE TABLE designations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       department_id UUID NOT NULL REFERENCES departments(id) ON DELETE CASCADE,
       title VARCHAR(100) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Core Employee Directory
   CREATE TABLE employees (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       employee_code VARCHAR(30) NOT NULL UNIQUE, -- e.g. EMP-00104
       company_id UUID NOT NULL REFERENCES companies(id) ON DELETE RESTRICT,
       department_id UUID NOT NULL REFERENCES departments(id) ON DELETE RESTRICT,
       designation_id UUID NOT NULL REFERENCES designations(id) ON DELETE RESTRICT,
       manager_id UUID REFERENCES employees(id) ON DELETE SET NULL,
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       email VARCHAR(255) NOT NULL UNIQUE,
       phone VARCHAR(40),
       date_of_birth DATE NOT NULL,
       date_of_joining DATE NOT NULL,
       employment_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (employment_status IN ('PROBATION', 'ACTIVE', 'ON_LEAVE', 'TERMINATED')),
       bank_account_number VARCHAR(50),
       bank_sort_code VARCHAR(20),
       tax_code VARCHAR(30),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_employees_company_dept ON employees(company_id, department_id, employment_status);

   -- Daily Shift Configuration
   CREATE TABLE shifts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(60) NOT NULL, -- e.g. Standard Day Shift
       start_time TIME NOT NULL,  -- e.g. 09:00:00
       end_time TIME NOT NULL,    -- e.g. 17:00:00
       grace_period_minutes INT NOT NULL DEFAULT 15,
       standard_work_hours NUMERIC(4, 2) NOT NULL DEFAULT 8.00
   );

   -- Daily Attendance Records
   CREATE TABLE attendance_records (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       employee_id UUID NOT NULL REFERENCES employees(id) ON DELETE CASCADE,
       attendance_date DATE NOT NULL,
       shift_id UUID REFERENCES shifts(id) ON DELETE SET NULL,
       clock_in TIMESTAMPTZ,
       clock_out TIMESTAMPTZ,
       late_minutes INT NOT NULL DEFAULT 0,
       early_leaving_minutes INT NOT NULL DEFAULT 0,
       overtime_hours NUMERIC(4, 2) NOT NULL DEFAULT 0.00,
       total_work_hours NUMERIC(4, 2) NOT NULL DEFAULT 0.00,
       status VARCHAR(20) NOT NULL DEFAULT 'PRESENT' CHECK (status IN ('PRESENT', 'ABSENT', 'HALF_DAY', 'ON_LEAVE', 'HOLIDAY')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_employee_date UNIQUE (employee_id, attendance_date)
   );

   CREATE INDEX idx_attendance_lookup ON attendance_records(attendance_date, employee_id, status);

   -- Leave Categories and Allocations
   CREATE TABLE leave_types (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_id UUID NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
       name VARCHAR(50) NOT NULL, -- Annual, Sick, Maternity, Unpaid
       annual_allowance_days NUMERIC(4, 1) NOT NULL,
       is_paid BOOLEAN NOT NULL DEFAULT TRUE
   );

   CREATE TABLE leave_requests (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       employee_id UUID NOT NULL REFERENCES employees(id) ON DELETE CASCADE,
       leave_type_id UUID NOT NULL REFERENCES leave_types(id) ON DELETE RESTRICT,
       start_date DATE NOT NULL,
       end_date DATE NOT NULL,
       total_days NUMERIC(4, 1) NOT NULL,
       reason TEXT,
       status VARCHAR(20) NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'MANAGER_APPROVED', 'HR_APPROVED', 'REJECTED')),
       reviewed_by UUID REFERENCES employees(id) ON DELETE SET NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Payroll Runs and Payslips
   CREATE TABLE payroll_runs (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_id UUID NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
       pay_period_month INT NOT NULL CHECK (pay_period_month BETWEEN 1 AND 12),
       pay_period_year INT NOT NULL,
       total_gross NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       total_deductions NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       total_net NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       is_finalized BOOLEAN NOT NULL DEFAULT FALSE,
       finalized_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_payroll_period UNIQUE (company_id, pay_period_year, pay_period_month)
   );

   CREATE TABLE payslips (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       payroll_run_id UUID NOT NULL REFERENCES payroll_runs(id) ON DELETE CASCADE,
       employee_id UUID NOT NULL REFERENCES employees(id) ON DELETE RESTRICT,
       basic_salary NUMERIC(10, 2) NOT NULL,
       allowances_total NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       overtime_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       tax_deduction NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       pension_deduction NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       unpaid_leave_penalty NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       net_salary NUMERIC(10, 2) NOT NULL,
       payment_status VARCHAR(20) NOT NULL DEFAULT 'UNPAID' CHECK (payment_status IN ('UNPAID', 'PROCESSING', 'PAID')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A production HRMS backend exposes the following primary endpoints:

.. list-table:: Primary HRMS REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/employees``
     - Fetch employees with filters for department, company, and employment status.
   * - ``POST``
     - ``/api/v1/telemetry/punch``
     - Ingest biometric clock-in/out swipe with duplicate punch lock protection.
   * - ``GET``
     - ``/api/v1/attendance/today``
     - HR dashboard summary showing present, absent, late, and overtime counts.
   * - ``POST``
     - ``/api/v1/leave/requests``
     - Employee submits leave request; triggers manager notification.
   * - ``POST``
     - ``/api/v1/leave/requests/{id}/approve``
     - Manager/HR approves leave; deducts entitlement balance and marks attendance.
   * - ``POST``
     - ``/api/v1/payroll/calculate``
     - Draft monthly payroll run aggregating timesheets, overtime, and deductions.
   * - ``POST``
     - ``/api/v1/payroll/{id}/finalize``
     - Finalize payroll run, lock payslips, and generate BACS/SEPA bank export file.
   * - ``GET``
     - ``/api/v1/payslips/{id}/download.pdf``
     - Employee downloads encrypted PDF payslip with salary breakdown.
   * - ``POST``
     - ``/api/v1/recruitment/applicants/{id}/hire``
     - 1-click convert accepted candidate into active employee dossier.

Implementation Stages
---------------------

Construct this system in three progressive vertical slices:

Stage 1: Organization Hierarchy, Employee Profiles, and Attendance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Multi-company, department, and designation organizational tree.
2. Employee master directory with personal dossier, bank details, and document upload.
3. Shift configuration and biometric edge punch telemetry webhook ingress.
4. Daily attendance dashboard calculating late minutes, overtime, and absenteeism.
5. Role-based access control isolating HR Admins, Department Managers, and Staff.

Stage 2: Leave Management, Approvals, and Payroll Processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Leave categories, monthly accrual calculations, and balance ledgers.
2. Multi-tier leave approval workflow with automatic attendance synchronization.
3. Attendance-driven payroll calculation engine computing gross-to-net salary formulas.
4. Statutory deductions matrix for income tax withholding, pension, and benefits.
5. Automated generation of downloadable PDF payslips for employee self-service.

Stage 3: Recruitment ATS, Banking Exports, and Performance Reviews
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Job vacancy applicant tracking pipeline with resume upload and stage kanban.
2. 1-click candidate-to-employee onboarding transaction.
3. Bank direct deposit file generation (BACS, SEPA, NACHA) for automated payroll distribution.
4. Annual 360-degree appraisal reviews with OKR/KPI scorecards.
5. Audit log tracking salary changes, terminations, and employee document updates.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing an HRMS implementation, test these mission-critical operational behaviors:

1. **Biometric Punch Ingestion Idempotency**:
   Simulate an employee swiping an RFID card three times within 5 seconds at a gate turnstile.
   The edge receiver must use a Redis lock (``SETNX punch:{emp_id}:{date}:{type}``) to ingest
   the first swipe and ignore the subsequent duplicates without recording false double entries.
2. **Payroll Duplicate Run Prevention**:
   Verify that monthly payroll execution is strictly idempotent. Running the payroll calculation
   twice for the same company and month must reject the second request or refresh draft amounts
   without duplicating payslip line items or double-crediting bank disbursements.
3. **Concurrent Leave Request Race Condition**:
   Simulate an employee with 1 remaining day of annual leave opening two browser tabs and
   submitting two independent 1-day leave requests simultaneously. The database transaction
   must enforce row-level locking (``SELECT balance FROM leave_allocations FOR UPDATE``) to
   ensure only one request succeeds while the second fails with insufficient leave balance.
4. **Retroactive Timesheet Reconciliation**:
   Verify that if an HR administrator retroactively approves a missing attendance punch for a
   prior month after payroll has finalized, the system creates an explicit salary adjustment
   item for the next payroll cycle rather than modifying the closed month's accounting ledger.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`enterprise_resource_planning_system`: General ledger, multi-entity accounting, and ERP payroll.
- :doc:`project_management_system`: Project delivery, task Kanban boards, and billable timesheets.
- :doc:`customer_relationship_management_system`: Lead pipelines, customer dossiers, and billing.
- :doc:`school_management_system`: Academic rosters, teacher schedules, and student attendance.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, employee data privacy, and banking security.

