.. _hospital-management-system:

Hospital Management System (HMS): Inpatient EHR and Bed Allocation ERP
======================================================================

.. figure:: assets/hospital-management-system-architecture.svg
   :alt: Architectural diagram of a hospital management system illustrating inpatient bed management, clinical case files, diagnostic laboratories, medication dispensing, and consolidated billing.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise hospital management platform coordinates inpatient bed allocation (ADT), clinical EHR case files, computerized physician orders (CPOE), diagnostic labs, and consolidated discharge billing.

Overview
--------

A Hospital Management System (HMS, also known as a Hospital Information System - HIS) coordinates
the complex administrative, clinical, and operational ecosystems of multi-specialty medical centers,
tertiary care hospitals, and healthcare networks. While an outpatient Clinic Management System
(CMS) coordinates single-visit physician consultations and ambulatory appointments, an enterprise
hospital platform must govern multi-day **Inpatient Department (IPD)** stays, emergency room (ER)
admissions, surgical suites, and round-the-clock nursing care.

Building an enterprise hospital operating system requires solving mission-critical medical and
logistical challenges:

- **Inpatient Bed & Ward Management (ADT)**: Governing the Admission, Discharge, and Transfer
  (ADT) lifecycle across specialized wards (*Intensive Care Units - ICU*, *Cardiac Care - CCU*,
  *Surgical Wards*, *Pediatric Units*, *Private Cabins*), tracking occupancy states, and coordinating
  bed sanitization turnarounds.
- **Computerized Physician Order Entry (CPOE)**: Allowing attending physicians to prescribe
  diagnostic lab panels, radiology imaging, blood bank transfusions, and intravenous medications
  directly from digital patient charts.
- **Electronic Medication Administration Records (eMAR)**: Enforcing bedside barcode verification
  (the "Five Rights" of medication safety: *Right Patient, Right Drug, Right Dose, Right Route,
  Right Time*) to eliminate clinical administration errors.
- **Diagnostic Ancillaries (LIS & RIS)**: Ingesting telemetry from Laboratory Information Systems
  (pathology analyzers) and Radiology Information Systems (DICOM metadata and imaging reports).
- **Consolidated Discharge Billing**: Aggregating hundreds of disparate medical charge items
  (daily room rates, nursing care, surgeon fees, anesthesia, diagnostic tests, disposable surgical
  consumables, and pharmaceuticals) into an itemized invoice, reconciling third-party health
  insurance (TPA) claims, deductibles, and co-pays.
- **Emergency "Break-Glass" Access**: Permitting emergency physicians to override clinical privacy
  locks when treating unconscious trauma patients, backed by automated compliance audit alerts.

This blueprint guides software engineers in architecting a high-reliability hospital platform
that adheres to international healthcare informatics standards (HL7, FHIR, DICOM) and patient
privacy mandates (HIPAA, GDPR).

Core System Architecture
------------------------

A production hospital operating platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Inpatient Bed Manager (IPD)**
     - Coordinate ward layouts, bed occupancy tracking, emergency admissions, ward transfers,
       and housekeeping sanitization states.
     - ``HospitalWard``, ``HospitalRoom``, ``HospitalBed``, ``BedState``, ``AdmissionRecord``
   * - **Outpatient Triage (OPD)**
     - Manage outpatient physician schedules, multi-specialty triage queues, token ticketing,
       and ambulatory consultation records.
     - ``PhysicianRoster``, ``OpdQueueToken``, ``ConsultationEncounter``, ``SpecialtyClinic``
   * - **Clinical EHR & Case Files**
     - Maintain continuous inpatient case files, nursing shift handoff logs, daily progress
       SOAP notes, and Operation Theater (OT) surgical team rosters.
     - ``ClinicalCase``, ``ProgressNote``, ``VitalsLog``, ``SurgicalSchedule``, ``AllergyDossier``
   * - **CPOE & Inpatient Pharmacy**
     - Process physician medication orders, verify drug-drug interactions, dispense ward stock,
       and enforce bedside barcode eMAR administration.
     - ``PrescriptionOrder``, ``MedicationAdministration``, ``DrugFormulary``, ``WardDispenseBatch``
   * - **Diagnostic Labs (LIS / RIS)**
     - Schedule pathology and imaging orders, track biological sample collection barcoding,
       record test results, and store signed diagnostic reports.
     - ``LabOrder``, ``SampleSpecimen``, ``LabTestResult``, ``RadiologyStudy``, ``DicomReport``
   * - **Consolidated Billing & TPA**
     - Aggregate stay duration, procedures, medication, and test fees into final invoices;
       calculate insurance pre-authorizations, co-pays, and claim filings.
     - ``HospitalInvoice``, ``InvoiceChargeItem``, ``InsurancePolicy``, ``TpaClaim``, ``PaymentLedger``

Inpatient Bed Allocation and the ADT State Machine
--------------------------------------------------

Bed capacity is the central operational resource in any hospital:

.. list-table:: Inpatient Bed Lifecycle States
   :header-rows: 1
   :widths: 20 40 40

   * - Bed State
     - Clinical & Operational Triggers
     - System Actions & Locking Rules
   * - **Vacant**
     - Cleaned and inspected bed ready for immediate patient intake.
     - Available in the ward allocation picker; selectable by emergency and admission desks.
   * - **Reserved**
     - Assigned to an incoming elective surgery or pending emergency admission.
     - Temporarily locked via Redis distributed lock (TTL 60 min) to prevent double-booking.
   * - **Occupied**
     - Patient officially admitted and checked into the bed.
     - Accumulates daily room rate charges; links bed barcode to the patient's wristband UID.
   * - **Under Cleaning**
     - Patient discharged or transferred to another ward.
     - Dispatches an automated housekeeping notification; unavailable for new patient assignment.
   * - **Maintenance**
     - Medical gas outlets, monitoring telemetry, or motorized mechanics undergoing repair.
     - Flagged as out-of-service in hospital census metrics until clinical engineering clears.

The Admission-Discharge-Transfer (ADT) Sequence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When an inpatient transfer occurs (e.g., patient moving from Emergency to the ICU):

.. code-block:: text

   Admit (ER) ──> Assign Bed (ICU-04) ──> Clinical Transfer ──> Ward Bed (General-12) ──> Discharge
                       │                                            │
                       └──> Bed Marked 'Occupied'                   └──> ICU Bed Marked 'Cleaning'

1. An attending doctor initiates a transfer order in the clinical chart.
2. The bed coordinator selects a vacant destination bed (e.g., General Ward 12).
3. The system executes an atomic transaction:
   - Updates the prior bed (ICU-04) to ``UNDER_CLEANING``;
   - Sets the destination bed (General-12) to ``OCCUPIED``;
   - Closes the ICU room charge period and initiates General Ward billing rates.

CPOE Orders and the Bedside eMAR Verification Loop
--------------------------------------------------

Medication errors represent a severe clinical liability. A production HMS enforces closed-loop
medication administration:

1. **Doctor Prescribes (CPOE)**:
   The physician selects a drug from the hospital formulary (e.g., *Ceftriaxone 1g IV*).
   The clinical decision support engine verifies:
   - Patient allergy dossiers (flagging penicillin cross-reactivity);
   - Drug-drug interactions against currently active medications;
   - Renal dosage adjustments based on the patient's latest serum creatinine lab results.
2. **Pharmacy Verifies & Dispenses**:
   The hospital pharmacy reviews the order, dispenses unit-dose packaging, and assigns a unique
   dispense barcode label.
3. **Bedside eMAR Verification**:
   Before injecting or administering the dose, the nurse uses a mobile barcode scanner:
   - Scans the patient's wristband barcode (verifying Patient Identity);
   - Scans the medication packaging barcode (verifying Drug, Dose, and Route);
   - The application checks the schedule (verifying Timing).
   If all five parameters match, the administration is recorded into the electronic chart as
   ``ADMINISTERED`` with a cryptographic timestamp.

Consolidated Discharge Billing and Health Insurance (TPA)
---------------------------------------------------------

Hospital billing aggregates hundreds of individual services across a patient's multi-day stay:

.. math::

   \text{Total Hospital Bill} = \sum (\text{Bed Days} \times \text{Daily Rate}) + \sum \text{Surgical Procedures} + \sum \text{Diagnostic Tests} + \sum \text{Pharmacy Drugs}

Where:

- **Bed Days**: Prorated daily rates segmented by ward type (ICU rate vs. General Ward rate).
- **Surgical Procedures**: Operation theater hourly rate, chief surgeon fee, assistant fees, and anesthesia.
- **Diagnostic Tests**: Laboratory pathology tests and radiology imaging studies.
- **Pharmacy Drugs**: Consumed intravenous fluids, medications, and disposable medical devices.

Third-Party Administrator (TPA) Claim Settlement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When health insurance is applied:

1. The hospital pre-authorization desk submits an initial estimated expense to the insurer (TPA).
2. The insurer approves a guaranteed claim cap (e.g., $10,000 maximum pre-authorized).
3. At discharge, the billing engine computes:
   - Total approved claim covered by insurer;
   - Patient deductible and co-pay balance (e.g., 10% co-insurance);
   - Non-covered medical items (luxury room differentials, specialized toiletries).
4. Upon settlement of the co-pay, the system issues the **Discharge Clearance Slip**, unlocking
   the patient's clinical exit summary and returning the bed to housekeeping.

Emergency "Break-Glass" Access Protocol
---------------------------------------

In trauma and critical emergency scenarios, seconds count:

- If an unconscious patient arrives in the Emergency Department, an ER physician may not have
  prior established consent or assigned clinical relationships.
- The physician activates the **Break-Glass Emergency Protocol** on the terminal.
- The system immediately grants full read-and-write access to the patient's prior medical records,
  allergies, and surgical history.
- The action triggers an immediate high-priority audit notification to the hospital's Chief
  Medical Officer and compliance auditor. A formal clinical justification must be submitted
  within 24 hours to comply with HIPAA regulations.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the hospital management domain:

.. code-block:: sql

   -- Medical Specialties and Hospital Departments
   CREATE TABLE departments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Cardiology, Neurology, Pediatrics, Orthopedics
       code VARCHAR(20) NOT NULL UNIQUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Physicians and Medical Consultants
   CREATE TABLE physicians (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       department_id UUID NOT NULL REFERENCES departments(id) ON DELETE RESTRICT,
       full_name VARCHAR(100) NOT NULL,
       medical_license_number VARCHAR(50) NOT NULL UNIQUE,
       specialization VARCHAR(100) NOT NULL,
       phone VARCHAR(40),
       email VARCHAR(255) NOT NULL UNIQUE,
       consultation_fee NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       is_on_duty BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Master Patient Index (MPI)
   CREATE TABLE patients (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       medical_record_number VARCHAR(30) NOT NULL UNIQUE, -- e.g. MRN-2024-99812
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       date_of_birth DATE NOT NULL,
       gender VARCHAR(10) NOT NULL CHECK (gender IN ('MALE', 'FEMALE', 'OTHER')),
       blood_group VARCHAR(5),
       allergies_summary TEXT,
       emergency_contact_phone VARCHAR(40) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_patients_mrn_name ON patients(medical_record_number, last_name);

   -- Hospital Wards and Physical Bed Inventory
   CREATE TABLE hospital_wards (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(80) NOT NULL, -- e.g., ICU, CCU, Surgical Ward 3A
       ward_type VARCHAR(30) NOT NULL CHECK (ward_type IN ('ICU', 'CCU', 'GENERAL', 'PRIVATE', 'PEDIATRIC')),
       daily_rate NUMERIC(10, 2) NOT NULL,
       total_beds INT NOT NULL DEFAULT 0
   );

   CREATE TABLE hospital_beds (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       ward_id UUID NOT NULL REFERENCES hospital_wards(id) ON DELETE CASCADE,
       bed_number VARCHAR(20) NOT NULL, -- e.g., BED-ICU-04
       state VARCHAR(20) NOT NULL DEFAULT 'VACANT' CHECK (state IN ('VACANT', 'RESERVED', 'OCCUPIED', 'UNDER_CLEANING', 'MAINTENANCE')),
       current_patient_id UUID REFERENCES patients(id) ON DELETE SET NULL,
       barcode_uid VARCHAR(50) NOT NULL UNIQUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_bed_in_ward UNIQUE (ward_id, bed_number)
   );

   CREATE INDEX idx_beds_state ON hospital_beds(ward_id, state);

   -- Inpatient Admissions (ADT Records)
   CREATE TABLE inpatient_admissions (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       patient_id UUID NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
       admitting_physician_id UUID NOT NULL REFERENCES physicians(id) ON DELETE RESTRICT,
       bed_id UUID NOT NULL REFERENCES hospital_beds(id) ON DELETE RESTRICT,
       admission_type VARCHAR(20) NOT NULL DEFAULT 'ELECTIVE' CHECK (admission_type IN ('ELECTIVE', 'EMERGENCY', 'TRANSFER')),
       admission_date TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       discharge_date TIMESTAMPTZ,
       admission_diagnosis TEXT NOT NULL,
       discharge_summary TEXT,
       status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'DISCHARGED', 'TRANSFERRED'))
   );

   -- CPOE: Diagnostic Lab and Imaging Orders
   CREATE TABLE diagnostic_orders (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       admission_id UUID REFERENCES inpatient_admissions(id) ON DELETE CASCADE,
       patient_id UUID NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
       ordering_physician_id UUID NOT NULL REFERENCES physicians(id) ON DELETE RESTRICT,
       order_type VARCHAR(20) NOT NULL CHECK (order_type IN ('LABORATORY', 'RADIOLOGY', 'PATHOLOGY')),
       test_name VARCHAR(150) NOT NULL, -- e.g. Full Blood Count, Chest X-Ray
       priority VARCHAR(20) NOT NULL DEFAULT 'ROUTINE' CHECK (priority IN ('ROUTINE', 'URGENT', 'STAT')),
       status VARCHAR(20) NOT NULL DEFAULT 'ORDERED' CHECK (status IN ('ORDERED', 'COLLECTED', 'PROCESSING', 'COMPLETED', 'CANCELLED')),
       results_data JSONB,
       report_file_url TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- CPOE: Medication Orders and Bedside eMAR
   CREATE TABLE medication_orders (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       admission_id UUID NOT NULL REFERENCES inpatient_admissions(id) ON DELETE CASCADE,
       patient_id UUID NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
       physician_id UUID NOT NULL REFERENCES physicians(id) ON DELETE RESTRICT,
       medication_name VARCHAR(150) NOT NULL,
       dosage VARCHAR(50) NOT NULL,       -- e.g. 500mg
       route VARCHAR(30) NOT NULL,        -- ORAL, IV, IM, TOPICAL
       frequency VARCHAR(50) NOT NULL,    -- TID, BID, QDS, PRN
       start_date TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       end_date TIMESTAMPTZ,
       status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'DISCONTINUED', 'COMPLETED'))
   );

   CREATE TABLE emar_administrations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       medication_order_id UUID NOT NULL REFERENCES medication_orders(id) ON DELETE CASCADE,
       nurse_staff_id UUID NOT NULL,
       administered_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       patient_barcode_scanned VARCHAR(50) NOT NULL,
       drug_barcode_scanned VARCHAR(50) NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'ADMINISTERED' CHECK (status IN ('ADMINISTERED', 'REFUSED', 'OMITTED')),
       notes TEXT
   );

   -- Consolidated Hospital Billing and Insurance Claims
   CREATE TABLE hospital_invoices (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_number VARCHAR(50) NOT NULL UNIQUE,
       admission_id UUID NOT NULL REFERENCES inpatient_admissions(id) ON DELETE CASCADE,
       patient_id UUID NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
       bed_charges_total NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       diagnostic_charges_total NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       pharmacy_charges_total NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       surgical_charges_total NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       total_gross_amount NUMERIC(12, 2) NOT NULL,
       insurance_covered_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       patient_copay_due NUMERIC(12, 2) NOT NULL,
       payment_status VARCHAR(20) NOT NULL DEFAULT 'UNPAID' CHECK (payment_status IN ('UNPAID', 'PARTIALLY_PAID', 'PAID', 'SETTLED_TPA')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A hospital management backend exposes the following primary endpoints:

.. list-table:: Primary Hospital ERP REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/ipd/wards/occupancy``
     - Fetch real-time visual census of wards, room numbers, and bed occupancy states.
   * - ``POST``
     - ``/api/v1/ipd/admissions``
     - Admit patient to target bed with atomic state locking (`VACANT → OCCUPIED`).
   * - ``POST``
     - ``/api/v1/ipd/admissions/{id}/transfer``
     - Execute inpatient bed transfer; moves prior bed to `UNDER_CLEANING`.
   * - ``POST``
     - ``/api/v1/cpoe/diagnostic-orders``
     - Doctor issues lab or radiology test panel with clinical priority (`ROUTINE`, `STAT`).
   * - ``POST``
     - ``/api/v1/cpoe/medications``
     - Doctor prescribes inpatient drug with automated interaction checking.
   * - ``POST``
     - ``/api/v1/emar/administer``
     - Nurse scans wristband and medication barcodes for verified bedside dispensing.
   * - ``POST``
     - ``/api/v1/clinical/break-glass``
     - Emergency doctor overrides clinical chart privacy lock with mandatory compliance alert.
   * - ``GET``
     - ``/api/v1/billing/invoices/{admission_id}/calculate``
     - Generate consolidated bill aggregating bed days, surgical fees, lab tests, and drugs.
   * - ``POST``
     - ``/api/v1/ipd/admissions/{id}/discharge``
     - Finalize discharge summary, settle invoice balance, and release bed to housekeeping.

Implementation Stages
---------------------

Construct this system in three progressive vertical slices:

Stage 1: Hospital Hierarchy, Patient Index, and Bed Allocation (ADT)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Medical specialties, department registry, and physician shift rosters.
2. Master Patient Index (MPI) with demographic details, medical record numbers, and allergies.
3. Graphical inpatient ward floor plan with bed state management (`Vacant`, `Occupied`, `Cleaning`).
4. Inpatient admission and discharge workflows with atomic bed reservation locking.
5. Outpatient consultation queue manager and token display ticker.

Stage 2: Clinical EHR Case Files, CPOE, and Bedside eMAR
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Structured inpatient clinical case files with daily progress notes and vitals charts.
2. Computerized Physician Order Entry (CPOE) for pathology and radiology imaging tests.
3. Inpatient drug formulary with automated drug-drug interaction warning checks.
4. Mobile bedside barcode scanner integration for verified eMAR medication administration.
5. Emergency "break-glass" clinical chart access override with 24-hour audit alerts.

Stage 3: Diagnostic Labs, Consolidated Inpatient Billing, and TPA Claims
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Pathology laboratory analyzer telemetry integration and automated test result entry.
2. Operation Theater (OT) surgical team scheduling and anesthesia record keeping.
3. Consolidated billing compiler aggregating bed days, lab tests, medications, and surgeon fees.
4. Health insurance TPA pre-authorization, co-pay calculation, and claim settlement.
5. Electronic discharge summary generator rendering official signed PDF medical archives.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a hospital management system, test these mission-critical operational behaviors:

1. **Atomic Bed Reservation Under Emergency Surges**:
   Simulate two intake receptionists simultaneously attempting to assign the last available ICU
   bed to two incoming trauma patients. The system must enforce distributed row-level locking
   (``SELECT ... FOR UPDATE``) to ensure exactly one reservation succeeds while the second
   fails with an explicit bed collision alert.
2. **Ghost Occupancy and Housekeeping Turnaround**:
   Verify that when a patient is discharged, the bed state automatically transitions to
   ``UNDER_CLEANING`` and dispatches a notification to the housekeeping terminal. The bed
   must remain unassignable to incoming admissions until a housekeeping staff member explicitly
   marks it as sanitized and inspected (``VACANT``).
3. **Strict Medication Allergy Contraindication Enforcement**:
   Verify that if a physician attempts to prescribe a penicillin-class antibiotic to a patient
   with a documented penicillin allergy in their chart, the CPOE service rejects the order
   with a critical clinical safety warning that requires explicit supervisory override.
4. **Emergency Break-Glass Audit Trail Compliance**:
   Simulate an ER doctor invoking the break-glass emergency override on an unauthorized patient
   chart. Verify that within 5 seconds, an immutable audit event is written to the HIPAA compliance
   log, and an automated alert is dispatched to the hospital Chief Medical Officer.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`clinic_management_system`: Outpatient EMR, doctor schedules, and public web booking.
- :doc:`enterprise_resource_planning_system`: General ledger, warehouse inventory, and hospital ERP.
- :doc:`human_resource_management_system`: Staff rosters, biometric attendance, and payroll.
- :doc:`school_management_system`: Multi-branch academic structures and gate telemetry.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, HIPAA compliance, and data encryption.

