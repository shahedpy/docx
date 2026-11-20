.. _school-management-system:

School Management System: Student Information System and Campus ERP
===================================================================

.. figure:: assets/school-management-system-architecture.svg
   :alt: Architectural diagram of a multi-branch school management and campus ERP system illustrating academic structures, student and parent portals, attendance tracking, exam gradebooks, tuition fee billing, and campus logistics.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise school management system unifies multi-branch academic hierarchies, parent-student-teacher portals, biometric attendance, weighted GPA gradebooks, and tuition fee ledgers.

Overview
--------

A School Management System (also known as a Student Information System - SIS or Campus ERP)
coordinates the end-to-end administrative, academic, and financial operations of primary
and secondary schools (K-12), multi-campus academies, and collegiate institutions. While a
Learning Management System (LMS) focuses specifically on delivering digital course content
and online quizzes, an institutional SIS coordinates the physical and legal operations of
the school entity.

Building an enterprise campus ERP requires solving structural and operational challenges:

- **Multi-Branch Institutional Hierarchy**: Coordinating multi-campus operations across
  independent branches while maintaining standardized academic sessions, grades, sections,
  subject curricula, and weekly period timetables.
- **Four-Stakeholder Access Governance (RBAC)**: Providing distinct, permission-isolated
  portals for **Administrators** (branch finances, staff payroll, compliance), **Teachers**
  (period attendance, homework dispatch, exam marks entry), **Parents** (fee payments,
  live bus tracking, academic progress), and **Students** (homework submission, timetables,
  digital library).
- **Tuition Fee Schedules and Double-Entry Accounting**: Managing multi-head fee structures
  (tuition, lab fees, transport, hostel), flexible installment plans (monthly, quarterly,
  annual), automated sibling discounts, and late payment penalties.
- **Biometric Attendance and Parent Safety Alerts**: Ingesting real-time RFID card swipes
  and biometric fingerprint scans from physical campus gates, triggering instant automated
  SMS notifications to parents upon student arrival and departure.
- **Examination Master and Report Card Generation**: Administering continuous assessments,
  term examinations, weighted GPA calculation scales, and batch generation of printable
  PDF terminal report cards.
- **Campus Logistics**: Managing school bus transportation routes, library book cataloging,
  and official certificate issuance (Transfer Certificates, Character Certificates).

This blueprint guides software engineers in architecting a high-reliability educational
operating system that balances rigorous academic record keeping with real-time parent
communication.

Core System Architecture
------------------------

A production school management platform coordinates six primary functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Academic Hierarchy**
     - Model multi-branch campuses, academic years, grades, sections, subjects, and weekly
       period timetables; execute annual batch student session promotions.
     - ``Campus``, ``AcademicSession``, ``GradeLevel``, ``Section``, ``Subject``, ``TimetableSlot``
   * - **Student & Parent CRM**
     - Manage student admissions, guardian linkages, emergency medical notes, digital
       RFID identification cards, and authenticated parent-student mobile portals.
     - ``Student``, ``Guardian``, ``StudentDossier``, ``RfidCard``, ``EnrollmentHistory``
   * - **Exam Master & Gradebook**
     - Schedule term examinations, record continuous assessment marks, compute cumulative
       GPA and letter grades, and compile automated PDF report cards.
     - ``ExamSchedule``, ``AssessmentComponent``, ``ExamGrade``, ``ReportCard``, ``GpaScale``
   * - **Biometric Attendance**
     - Ingest gate RFID swipes, track period-wise classroom attendance, monitor minimum
       exam eligibility thresholds (75%), and dispatch instant SMS parent alerts.
     - ``AttendanceRecord``, ``BiometricGateEvent``, ``ParentSmsAlert``, ``StaffTimesheet``
   * - **Tuition Fee Ledger**
     - Administer multi-head fee structures, payment installment plans, automated sibling
       discounts, late fine calculation, and payment gateway checkout.
     - ``FeeCategory``, ``StudentFeeInvoice``, ``FeePayment``, ``DiscountRule``, ``LatePenalty``
   * - **Campus Logistics & Operations**
     - Coordinate library book cataloging and borrowing, school bus GPS routes and stops,
       hostel bed assignments, and transfer certificate generation.
     - ``LibraryBook``, ``BookLoan``, ``BusRoute``, ``HostelRoom``, ``OfficialCertificate``

Academic Hierarchy, Session Rollover, and Timetable Scheduling
--------------------------------------------------------------

The backbone of a school ERP is its relational academic structure:

.. code-block:: text

   Campus Branch (e.g. Oxford Central)
     └── Academic Session (e.g. 2024-2025)
           └── Grade Level (e.g. Grade 10)
                 └── Section (e.g. Section A)
                       ├── Enrolled Students (35 Students)
                       ├── Class Teacher Assignment
                       └── Weekly Period Timetable (Mon-Fri, Periods 1-8)

- **Timetable Collision Solver**: The timetable scheduling engine maps teachers and
  classrooms to weekly subject periods. It enforces strict hard constraints:

  - A teacher cannot be scheduled in two different classrooms during the same period;
  - A physical facility (e.g., Chemistry Lab, Gymnasium) cannot be assigned to multiple
    sections simultaneously;
  - Daily subject distribution limits (e.g., maximum two Math periods per day).

- **Annual Academic Session Rollover**: At the close of an academic year, the promotion
  engine transitions students in bulk:

  - Passing students advance from Grade 9-A to Grade 10-A;
  - Failing students are retained in Grade 9;
  - Final-year students graduate to alumni status.

  All historical grades, fee receipts, and attendance records from previous sessions
  remain permanently archived and immutably accessible.

Stakeholder Roles and Scoped Portals (RBAC)
-------------------------------------------

The platform enforces strict role-based data boundaries across four primary user personas:

1. **School Administrators**:

   - Institutional dashboard tracking multi-branch student counts, faculty attendance,
     fee collection trajectories, and operational expenses;
   - Staff payroll calculation, human resource leave management, and government reporting;
   - Official certificate generator: automatically populating Transfer Certificates (TC)
     and Conduct Certificates with verified historical academic data.

2. **Teachers and Faculty**:

   - Mobile-optimized classroom dashboard for taking morning or period-by-period attendance
     in under 60 seconds;
   - Digital gradebook for entering quiz, midterm, and project scores with automated
     weighted percentage recalculations;
   - Homework assignment dispatcher with file attachments, due dates, and submission tracking.

3. **Parents and Guardians**:

   - Unified family portal linking all enrolled siblings under a single parent login;
   - Instant push notifications for attendance gate arrivals, disciplinary notes, and homework;
   - One-click online tuition fee payment with downloadable official tax invoices;
   - Live GPS tracking of their child's school bus route with estimated pickup arrival times.

4. **Students**:

   - Personalized timetable schedule, homework submission portal, and digital syllabus downloads;
   - Digital library catalog search with online book reservation and loan history;
   - Computer-Based Testing (CBT) interface for online quizzes and practice assessments.

Examination Master, Weighted GPA, and Report Card Compilation
-------------------------------------------------------------

Evaluating academic performance requires robust, flexible grading frameworks:

- **Weighted Assessment Schemes**: Each course combines multiple evaluation components:

  .. code-block:: text

     Final Grade = (Homework * 0.10) + (Quizzes * 0.20) + (Midterm Exam * 0.30) + (Final Exam * 0.40)

- **Configurable Grading Scales**: The platform supports diverse national and international
  grading standards:
  - Standard 4.0 / 5.0 GPA scale (Letter grades A+, A, B...);
  - Percentage-based grading with division ranking (Distinction, First Division);
  - Competency-based qualitative remarks (e.g., *Exceeds Expectations*, *Needs Improvement*).
- **Automated PDF Report Card Compilation**: At the end of a term, background worker queues
  compile comprehensive PDF report cards for every student. The report card aggregates
  subject marks, class average comparisons, attendance percentages, extracurricular remarks,
  and principal digital signatures, ready for parent download or bulk printing.

Biometric / RFID Attendance and Real-Time Parent Notifications
--------------------------------------------------------------

Student safety and campus accountability depend on real-time gate telemetry:

- **Edge Device Ingestion**: Physical RFID turnstiles and biometric fingerprint scanners
  at school entry gates post ingress events to an edge API endpoint:

  .. code-block:: text

     POST /api/v1/telemetry/gate-swipe
     {"rfid_card_uid": "E200341201", "gate_id": "MAIN_GATE_IN", "timestamp": "2024-09-12T08:02:14Z"}

- **Real-Time Event Dispatcher**: The gateway resolves the RFID UID to the student record,
  marks the morning attendance as ``PRESENT``, and fires an asynchronous message queue job:

  - Dispatches an automated SMS/WhatsApp alert to registered parents:
    *"Alex arrived at school at 8:02 AM."*
  - If a student has not scanned in by the cutoff time (e.g., 8:30 AM), an automated
    ``ABSENT`` alert is dispatched to parents to investigate unexcused truancy.

- **Exam Eligibility Safeguard**: The system tracks cumulative attendance percentages,
  automatically alerting counselors and locking exam hall tickets if a student's attendance
  falls below the statutory 75% threshold.

Tuition Fee Structure, Installments, and Accounting
---------------------------------------------------

Tuition revenue management demands enterprise financial controls:

- **Multi-Head Fee Schedule**: Fee structures are defined per grade and category:

  - *Academic Tuition*: Core curriculum fee;
  - *Facilities & Labs*: Computer science, chemistry lab, and sports facility charges;
  - *Auxiliary Logistics*: School bus transport fees (zoned by distance) and hostel boarding fees.

- **Installment Plans & Sibling Discounts**:

  - Supports flexible payment schedules: single annual payment (with 5% early discount),
    quarterly payments, or 10-month recurring installments;
  - Sibling discount rules: automatically applying a 15% discount to the second child and
    25% to the third child enrolled from the same guardian account.

- **Automated Late Fee Penalties**: If an installment is unpaid past the due date, the
  billing engine automatically applies a configured daily or monthly late penalty fee.
- **Double-Entry General Ledger**: All fee collections, refunds, and scholarship concessions
  are recorded into double-entry accounting ledgers, generating monthly Income vs. Expense
  audit reports for school boards.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the school management domain:

.. code-block:: sql

   -- Multi-Branch Campuses and Academic Sessions
   CREATE TABLE campuses (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL UNIQUE, -- e.g., Oxford High School Central Campus
       code VARCHAR(20) NOT NULL UNIQUE,
       address TEXT NOT NULL,
       phone VARCHAR(50) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE academic_sessions (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       campus_id UUID NOT NULL REFERENCES campuses(id) ON DELETE CASCADE,
       name VARCHAR(50) NOT NULL, -- e.g., 2024-2025
       start_date DATE NOT NULL,
       end_date DATE NOT NULL,
       is_current BOOLEAN NOT NULL DEFAULT FALSE,
       CONSTRAINT uq_campus_session UNIQUE (campus_id, name)
   );

   -- Grades, Sections, and Subjects
   CREATE TABLE grade_levels (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       campus_id UUID NOT NULL REFERENCES campuses(id),
       name VARCHAR(50) NOT NULL, -- e.g., Grade 10
       numeric_order INT NOT NULL
   );

   CREATE TABLE sections (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       grade_level_id UUID NOT NULL REFERENCES grade_levels(id) ON DELETE CASCADE,
       name VARCHAR(20) NOT NULL, -- e.g., Section A
       room_number VARCHAR(50),
       class_teacher_id UUID NOT NULL REFERENCES auth_users(id),
       CONSTRAINT uq_grade_section UNIQUE (grade_level_id, name)
   );

   CREATE TABLE subjects (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       grade_level_id UUID NOT NULL REFERENCES grade_levels(id),
       name VARCHAR(100) NOT NULL, -- e.g., Mathematics, Physics
       code VARCHAR(20) NOT NULL,
       credit_hours NUMERIC(3, 1) NOT NULL DEFAULT 1.0
   );

   -- Students, Guardians, and Enrollment
   CREATE TABLE guardians (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL UNIQUE REFERENCES auth_users(id),
       full_name VARCHAR(150) NOT NULL,
       phone VARCHAR(50) NOT NULL,
       email VARCHAR(255),
       emergency_contact_phone VARCHAR(50) NOT NULL
   );

   CREATE TABLE students (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL UNIQUE REFERENCES auth_users(id),
       admission_number VARCHAR(50) NOT NULL UNIQUE,
       first_name VARCHAR(100) NOT NULL,
       last_name VARCHAR(100) NOT NULL,
       date_of_birth DATE NOT NULL,
       gender VARCHAR(20) NOT NULL,
       blood_group VARCHAR(10),
       rfid_card_uid VARCHAR(50) UNIQUE,
       guardian_id UUID NOT NULL REFERENCES guardians(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE student_enrollments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       student_id UUID NOT NULL REFERENCES students(id) ON DELETE CASCADE,
       session_id UUID NOT NULL REFERENCES academic_sessions(id),
       section_id UUID NOT NULL REFERENCES sections(id),
       roll_number INT NOT NULL,
       enrollment_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (enrollment_status IN ('ACTIVE', 'PROMOTED', 'RETAINED', 'TRANSFERRED', 'GRADUATED')),
       CONSTRAINT uq_session_student UNIQUE (session_id, student_id)
   );

   -- Biometric Gate Attendance Records
   CREATE TABLE attendance_records (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       student_id UUID NOT NULL REFERENCES students(id) ON DELETE CASCADE,
       session_id UUID NOT NULL REFERENCES academic_sessions(id),
       attendance_date DATE NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'PRESENT' CHECK (status IN ('PRESENT', 'ABSENT', 'LATE', 'HALF_DAY', 'EXCUSED')),
       ingress_time TIMESTAMPTZ,
       egress_time TIMESTAMPTZ,
       source VARCHAR(20) NOT NULL DEFAULT 'RFID_GATE' CHECK (source IN ('RFID_GATE', 'BIOMETRIC', 'TEACHER_MANUAL')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_student_date UNIQUE (student_id, attendance_date)
   );

   -- Examination Master and Marks
   CREATE TABLE examinations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       session_id UUID NOT NULL REFERENCES academic_sessions(id),
       name VARCHAR(100) NOT NULL, -- e.g., Midterm Term 1 2024
       start_date DATE NOT NULL,
       end_date DATE NOT NULL,
       is_grades_locked BOOLEAN NOT NULL DEFAULT FALSE
   );

   CREATE TABLE student_exam_marks (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       examination_id UUID NOT NULL REFERENCES examinations(id) ON DELETE CASCADE,
       student_id UUID NOT NULL REFERENCES students(id),
       subject_id UUID NOT NULL REFERENCES subjects(id),
       max_marks NUMERIC(5, 2) NOT NULL DEFAULT 100.00,
       obtained_marks NUMERIC(5, 2) NOT NULL,
       grade_letter VARCHAR(5),
       teacher_remarks TEXT,
       entered_by UUID NOT NULL REFERENCES auth_users(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_exam_student_subject UNIQUE (examination_id, student_id, subject_id)
   );

   -- Tuition Fee Ledger and Invoices
   CREATE TABLE student_fee_invoices (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_number VARCHAR(50) NOT NULL UNIQUE,
       student_id UUID NOT NULL REFERENCES students(id),
       session_id UUID NOT NULL REFERENCES academic_sessions(id),
       title VARCHAR(150) NOT NULL, -- e.g., Term 1 Tuition & Transport Fee
       due_date DATE NOT NULL,
       base_amount NUMERIC(10, 2) NOT NULL,
       discount_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       late_penalty_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       paid_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       payment_status VARCHAR(20) NOT NULL DEFAULT 'UNPAID' CHECK (payment_status IN ('UNPAID', 'PARTIAL', 'PAID', 'OVERDUE')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A school management backend exposes the following primary endpoints:

.. list-table:: Primary School ERP REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/academic/campuses/{id}/structure``
     - Retrieve complete campus hierarchy (sessions, grades, sections, classes).
   * - ``POST``
     - ``/api/v1/academic/timetables/generate``
     - Execute timetable scheduler with teacher and room collision validation.
   * - ``POST``
     - ``/api/v1/telemetry/gate-swipe``
     - Ingest edge RFID card swipe, mark attendance, and trigger parent SMS alert.
   * - ``POST``
     - ``/api/v1/attendance/classroom-batch``
     - Teacher submits section-wide daily attendance in a single batch payload.
   * - ``POST``
     - ``/api/v1/exams/{id}/marks``
     - Teacher records subject assessment scores with weighted GPA recalculation.
   * - ``GET``
     - ``/api/v1/exams/{id}/report-cards/{student_id}.pdf``
     - Generate compiled, signed terminal PDF report card for a student.
   * - ``POST``
     - ``/api/v1/fees/invoices/generate-term``
     - Batch generate tuition fee invoices applying automated sibling discounts.
   * - ``POST``
     - ``/api/v1/fees/invoices/{id}/pay``
     - Parent completes online fee payment via card or bank gateway.
   * - ``POST``
     - ``/api/v1/academic/sessions/promote-batch``
     - Execute end-of-year batch student promotion to next academic grade.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Multi-Branch Hierarchy, Student Enrollment, and Timetables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Multi-branch campus registry with academic sessions, grades, and sections.
2. Student admission and enrollment workflow with guardian contact linkages.
3. Teacher course subject assignments and weekly period timetable generator.
4. Role-based authentication isolating Admin, Teacher, Parent, and Student views.
5. Automated generation of printable student ID cards with barcodes or RFID tags.

Stage 2: Biometric Gate Attendance, Parent Alerts, and Exam Gradebook
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Edge API webhook receiver ingesting RFID card swipes from campus entrance gates.
2. Asynchronous notification worker dispatching instant SMS/WhatsApp arrival alerts to parents.
3. Mobile teacher portal for classroom period attendance recording.
4. Examination master for scheduling term tests and recording raw marks.
5. Continuous assessment calculator computing weighted GPAs and letter grades.

Stage 3: Tuition Fee Accounting, Sibling Discounts, and Report Cards
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Multi-head tuition fee matrix with recurring installment schedules.
2. Automated sibling discount engine and late fee penalty calculator.
3. Online parent fee payment checkout with official receipt generation.
4. Batch PDF report card compiler rendering student marks and attendance percentages.
5. Campus auxiliary modules: library cataloging, bus GPS route tracking, and transfer certificates.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a school ERP implementation, test these mission-critical operational behaviors:

1. **Timetable Collision Detection**:
   Simulate scheduling Teacher A to teach Grade 10-A Math in Period 3 while simultaneously
   scheduling Teacher A for Grade 9-B Physics in Period 3. The scheduler must reject the
   conflict with an explicit faculty collision error.
2. **Atomic Fee Payment Reconciliation**:
   Simulate a parent paying a tuition invoice online via webhook while a cashier at the
   school bursar desk simultaneously processes a cash payment for the same invoice.
   The database must enforce row-level locking (``SELECT ... FOR UPDATE``) to prevent
   over-crediting the invoice balance.
3. **Immutable Grade Locking Post-Publication**:
   Verify that once an examination's ``is_grades_locked`` boolean is set to ``true`` by
   the academic principal, subsequent ``PUT`` requests by teachers attempting to modify
   marks are rejected with ``403 Forbidden``. Grade modifications must require an authorized
   re-evaluation workflow.
4. **Session Rollover Data Isolation**:
   Confirm that executing an annual session promotion (Grade 9-A → Grade 10-A) preserves
   all historical report cards, attendance logs, and fee invoices under the prior academic
   session without overwriting historical primary keys.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`enterprise_resource_planning_system`: General ledger, multi-entity accounting, and payroll.
- :doc:`clinic_management_system`: Healthcare appointment booking and provider scheduling.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, biometric data privacy, and payment security.
- :doc:`../software_testing/api_testing/index`: Functional and concurrency test suites for institutional APIs.
