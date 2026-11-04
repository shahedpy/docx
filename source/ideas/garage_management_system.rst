.. _garage-management-system:

Garage Management System
========================

.. figure:: assets/garage-management-system-architecture.svg
   :alt: Architectural diagram of a garage management system illustrating customer vehicle intake, inspection checklists, job card state machine, bay scheduling, parts inventory, split-tax invoicing, and role boundaries.
   :align: center
   :width: 100%
   :class: topic-infographic

   A workshop platform synchronizes vehicle diagnostics, mechanic scheduling, parts inventory, and split-tax billing.

Overview
--------

A Garage Management System (GMS) coordinates the operational, mechanical, and
financial workflows of an automotive repair workshop or dealership service
center. Unlike generic retail or invoicing software, an auto repair system
must model physical workshop bays, track vehicle maintenance histories across
changing owners, enforce strict work order lifecycles, and handle dual-channel
parts consumption alongside split-rate taxation.

This project blueprint guides full-stack developers in building a robust,
production-grade workshop platform. It exercises relational data modeling,
finite state machine lifecycles, inventory concurrency control, calendar
scheduling, and role-based access control (RBAC).

Core System Architecture
------------------------

An effective garage management platform separates concerns across seven
interlocking domain modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Vehicle & Customer Registry**
     - Manage customer profiles, vehicle identification, odometer readings,
       and historical service records.
     - ``Customer``, ``Vehicle``, ``ServiceHistory``
   * - **Observation & Inspection**
     - Conduct structured multi-point vehicle health inspections (OBD-II,
       brakes, tires, fluids, suspension) to generate repair estimates.
     - ``ObservationLibrary``, ``InspectionChecklist``, ``InspectionItem``
   * - **Job Card (Work Order)**
     - Enforce the core repair lifecycle from check-in and customer estimate
       approval through active technician repair, quality checks, and delivery.
     - ``JobCard``, ``JobCardLabor``, ``JobCardPart``, ``MechanicAssignment``
   * - **Bay & Resource Scheduling**
     - Allocate physical workshop bays (lifts, alignment racks, diagnostic
       stalls) and balance technician daily schedules.
     - ``WorkshopBay``, ``BayBooking``, ``TechnicianSchedule``
   * - **Inventory & Parts Catalog**
     - Track parts stock, reorder thresholds, supplier purchase orders, and
       dual consumption (job card requisition vs. direct counter sales).
     - ``Part``, ``PartCategory``, ``Supplier``, ``StockMovement``, ``PurchaseOrder``
   * - **Invoicing & Split Taxation**
     - Convert approved work orders into itemized invoices with distinct tax
       lines for labor services versus physical parts, and record payments.
     - ``Invoice``, ``InvoiceLineItem``, ``TaxRate``, ``PaymentLedger``
   * - **Compliance & Reminders**
     - Maintain safety/emissions inspection records and trigger automated
       mileage- or time-based service due notifications.
     - ``ComplianceCertificate``, ``ServiceReminderRule``, ``NotificationLog``

Vehicle and Customer Management
-------------------------------

The vehicle is the central operational entity. A customer may own multiple
vehicles, and a vehicle may be sold to a new owner while retaining its
underlying service history.

Key data requirements:

- **Customer Profile**: Name, primary phone, email address, physical address,
  and notification preferences (SMS, email, WhatsApp).
- **Vehicle Profile**:

  - Vehicle Identification Number (VIN / Chassis Number): 17-character unique
    identifier.
  - License Registration Plate: Normalized string for quick workshop search.
  - Make, Model, Sub-model, Manufacture Year, and Engine Code.
  - Fuel Type (Gasoline, Diesel, Hybrid, EV) and Transmission (Manual, Automatic).
  - Current Odometer Reading (mileage in kilometers or miles), updated at every
    intake to calculate daily usage velocity and predict service due dates.

.. code-block:: text

   Customer (1) ──── owns ──── (N) Vehicle (1) ──── logged under ──── (N) JobCard

Job Card Lifecycle and State Machine
------------------------------------

The **Job Card** (also termed a *Repair Order* or *Work Order*) is the central
domain aggregate. To prevent unbilled labor, missing parts, or unauthorized
customer charges, state transitions must follow a strict finite state machine:

.. list-table:: Job Card State Machine Transitions
   :header-rows: 1
   :widths: 18 18 34 30

   * - Source State
     - Target State
     - Trigger / Event
     - System Invariants & Actions
   * - ``DRAFT``
     - ``CHECKED_IN``
     - Vehicle arrives at workshop.
     - Record odometer, fuel level, customer complaints, and intake photos.
   * - ``CHECKED_IN``
     - ``ESTIMATING``
     - Technician completes multi-point inspection.
     - Attach findings from Observation Library; draft labor hours and parts.
   * - ``ESTIMATING``
     - ``APPROVED``
     - Customer signs or confirms estimate.
     - Lock estimate lines; reserve inventory parts atomically.
   * - ``APPROVED``
     - ``IN_PROGRESS``
     - Assigned technician clocks into bay.
     - Link to workshop bay calendar; parts issued from stock.
   * - ``IN_PROGRESS``
     - ``QA_TESTING``
     - Technician completes mechanical repairs.
     - Supervisor road test, safety checklist, and torque verification.
   * - ``QA_TESTING``
     - ``INVOICED``
     - Work approved for customer settlement.
     - Lock job card from further technician edits; generate itemized invoice.
   * - ``INVOICED``
     - ``CLOSED``
     - Full payment recorded; vehicle handed over.
     - Update vehicle service log; schedule next service reminder.

If additional defects are uncovered during disassembly, the system must trigger a
**Supplementary Estimate** requiring separate customer re-approval before extra
parts or labor hours are committed.

Diagnostic Observation Library
------------------------------

Rather than relying on freeform text descriptions that produce inconsistent
invoicing, production workshops maintain a standardized **Observation Library**.
This library groups common vehicle systems into reusable inspection templates:

1. **Brakes & Hydraulics**: Rotor thickness, pad wear percentage, brake fluid
   moisture content, caliper slide pins, and line integrity.
2. **Engine & Powertrain**: Oil leaks, timing belt/chain condition, drive belts,
   cooling hoses, coolant boiling point, and OBD-II trouble codes.
3. **Suspension & Steering**: Struts, shock absorbers, ball joints, control arm
   bushings, tie rods, and wheel bearing play.
4. **Tires & Alignment**: Tread depth (inner, center, outer), tire pressure, dry
   rot, wheel balance, and camber/toe wear patterns.
5. **Electrical & Battery**: Cold cranking amps (CCA), resting voltage,
   alternator charging output, lighting, and wiper blades.

Each observation record includes a severity classification:

- **Immediate Safety Risk**: Mandatory repair (e.g. metal-to-metal brake pads).
- **Recommended Maintenance**: Due within 1,000 to 3,000 km (e.g. worn auxiliary belt).
- **Advisory / Monitoring**: Normal wear noted for next inspection.

Workshop Bay Scheduling and Resource Allocation
-----------------------------------------------

Workshop revenue depends on bay turnover and technician utilization.

- **Bay Modeling**: Physical workstations are cataloged by capability (e.g.,
  2-Post Hydraulic Lift, 4-Post Wheel Alignment Rack, Diagnostic / Electrical
  Bay, Wash & Detailing Stall).
- **Technician Dispatch**: Jobs are assigned to mechanics based on certifications
  (e.g., Master Technician, Auto Electrician, Lube Technician).
- **Flat-Rate vs. Actual Hours**: The system records both the standard billable
  flat-rate hours (e.g., 2.5 hours for an alternator replacement based on
  standard industry labor guides) and the technician's actual clocked duration.
  This allows calculating technician efficiency:

.. math::

   \text{Technician Efficiency} = \frac{\text{Billable Flat-Rate Hours}}{\text{Actual Clocked Labor Hours}} \times 100

Inventory and Parts Management
------------------------------

The inventory module handles two distinct sales channels:

1. **Job Card Requisitions**: Parts allocated to active repair jobs. When a job
   card moves to ``APPROVED``, requested parts are marked as *reserved*. When
   physically issued by the parts counter, stock on hand is permanently deducted.
2. **Over-the-Counter Sales ("Sale Part")**: Walk-in retail transactions where a
   customer or wholesale buyer purchases spare parts directly without workshop
   labor.

Key controls:

- **Reorder Thresholds**: Automatic purchase order creation when stock reaches
  the minimum safety buffer.
- **Cost vs. Retail Pricing**: Track unit purchase cost (FIFO or moving average)
  alongside retail list price and trade discount rates.
- **Supplier Tracking**: Track lead times, part numbers, and manufacturer warranties.

Split-Rate Invoicing and Accounting
-----------------------------------

Automotive repair billing carries unique taxation rules across most tax
jurisdictions:

- **Labor Charges**: Taxed as a professional service (e.g., Service Tax or
  specific VAT rates).
- **Parts and Consumables**: Taxed as tangible goods (e.g., Goods Sales Tax,
  standard VAT, or excise duties). Lubricants and shop supplies (cleaning
  solvents, rags) may carry specific environmental disposal surcharges.

.. list-table:: Sample Itemized Split-Tax Invoice Structure
   :header-rows: 1
   :widths: 35 15 15 15 20

   * - Item Description
     - Type
     - Net Amount
     - Tax Rate
     - Line Total
   * - Synthetic Oil & Filter Service (Labor)
     - Service
     - $65.00
     - 10% (Service)
     - $71.50
   * - 5W-30 Full Synthetic Motor Oil (5L)
     - Part
     - $48.00
     - 7% (Goods)
     - $51.36
   * - OEM Engine Oil Filter
     - Part
     - $14.00
     - 7% (Goods)
     - $14.98
   * - Environmental Disposal Fee (Waste Oil)
     - Surcharge
     - $4.50
     - 0% (Exempt)
     - $4.50
   * - **Totals**
     -
     - **$131.50**
     - **Tax: $10.84**
     - **$142.34**

The payment engine must handle multiple payment methods per invoice (e.g., split
payment across credit card and cash) and support partial advance deposits.

Domain Data Model
-----------------

Below is a relational schema representing the core entities and constraints:

.. code-block:: sql

   -- Customer Profile
   CREATE TABLE customers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       phone VARCHAR(20) NOT NULL,
       email VARCHAR(120),
       address TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Vehicle Registry
   CREATE TABLE vehicles (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       customer_id UUID NOT NULL REFERENCES customers(id) ON DELETE RESTRICT,
       vin VARCHAR(17) UNIQUE NOT NULL,
       license_plate VARCHAR(15) NOT NULL,
       make VARCHAR(50) NOT NULL,
       model VARCHAR(50) NOT NULL,
       manufacture_year INT NOT NULL,
       engine_code VARCHAR(30),
       fuel_type VARCHAR(20) NOT NULL,
       current_odometer INT NOT NULL DEFAULT 0,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Inventory Parts
   CREATE TABLE parts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       part_number VARCHAR(60) UNIQUE NOT NULL,
       description VARCHAR(200) NOT NULL,
       category VARCHAR(50) NOT NULL,
       unit_cost NUMERIC(10, 2) NOT NULL,
       selling_price NUMERIC(10, 2) NOT NULL,
       stock_quantity INT NOT NULL DEFAULT 0,
       reorder_level INT NOT NULL DEFAULT 5,
       supplier_id UUID REFERENCES suppliers(id)
   );

   -- Core Job Card
   CREATE TABLE job_cards (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       job_number VARCHAR(30) UNIQUE NOT NULL,
       vehicle_id UUID NOT NULL REFERENCES vehicles(id) ON DELETE RESTRICT,
       status VARCHAR(25) NOT NULL DEFAULT 'DRAFT',
       intake_odometer INT NOT NULL,
       fuel_level VARCHAR(20) NOT NULL,
       customer_complaints TEXT NOT NULL,
       assigned_mechanic_id UUID REFERENCES employees(id),
       assigned_bay_id UUID REFERENCES workshop_bays(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
       completed_at TIMESTAMPTZ
   );

   -- Job Card Requisitioned Parts
   CREATE TABLE job_card_parts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       job_card_id UUID NOT NULL REFERENCES job_cards(id) ON DELETE CASCADE,
       part_id UUID NOT NULL REFERENCES parts(id) ON DELETE RESTRICT,
       quantity INT NOT NULL CHECK (quantity > 0),
       unit_price NUMERIC(10, 2) NOT NULL,
       is_issued BOOLEAN NOT NULL DEFAULT FALSE
   );

   -- Job Card Labor Items
   CREATE TABLE job_card_labor (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       job_card_id UUID NOT NULL REFERENCES job_cards(id) ON DELETE CASCADE,
       service_description VARCHAR(200) NOT NULL,
       flat_rate_hours NUMERIC(4, 2) NOT NULL,
       hourly_rate NUMERIC(10, 2) NOT NULL,
       actual_hours NUMERIC(4, 2),
       technician_id UUID REFERENCES employees(id)
   );

REST API Design
---------------

Core endpoints for managing job card workflows and parts requisition:

.. list-table:: Primary API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Pattern
     - Action & Business Validation
   * - ``POST``
     - ``/api/v1/vehicles``
     - Register vehicle with VIN validation and link to customer profile.
   * - ``POST``
     - ``/api/v1/job-cards``
     - Initialize job card in ``DRAFT`` status with intake checklist.
   * - ``POST``
     - ``/api/v1/job-cards/{id}/observations``
     - Record multi-point diagnostic findings from the Observation Library.
   * - ``POST``
     - ``/api/v1/job-cards/{id}/parts``
     - Requisition part; verifies stock availability and reserves item.
   * - ``PATCH``
     - ``/api/v1/job-cards/{id}/status``
     - Execute lifecycle transition; verifies required prerequisite gates.
   * - ``POST``
     - ``/api/v1/job-cards/{id}/invoice``
     - Lock job card and generate itemized invoice with split taxation.
   * - ``GET``
     - ``/api/v1/workshop/calendar``
     - Query bay occupancy and technician schedules for a date range.

Implementation Stages
---------------------

To manage engineering complexity, build this application in three progressive
vertical slices:

Stage 1: Minimum Viable Product (Intake to Invoice)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Customer and vehicle registration forms with search by license plate.
2. Job card creation recording intake mileage, complaints, and fuel level.
3. Manual assignment of an available mechanic and basic labor tasks.
4. Line-item parts selection from a static catalog.
5. Invoicing with flat-rate sales tax and receipt generation.

Stage 2: Operational Workshop Engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Standardized Observation Library for structured multi-point vehicle checks.
2. Job card finite state machine with status transition guards.
3. Bay and lift calendar scheduling with double-booking prevention.
4. Real-time inventory tracking with atomic stock deductions and reorder alerts.
5. Counter sales module ("Sale Part") for direct walk-in retail parts sales.

Stage 3: Enterprise & Compliance Automation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Itemized split-rate taxation (labor service tax vs. parts goods tax).
2. Regulatory compliance logs (safety certificates, emissions test records).
3. Automated customer service reminders calculated from historical mileage velocity.
4. Technician efficiency analytics (billable hours vs. clocked duration).
5. Role-based access boundaries (Service Advisor, Mechanic, Storekeeper, Cashier).

Verification and Concurrency Edge Cases
---------------------------------------

When testing and auditing a garage management implementation, verify the
following critical business edge cases:

1. **Inventory Reservation Race Conditions**:
   When multiple service advisors draft repair estimates simultaneously for a
   low-stock part, verify that reservations use database-level atomic locking
   (e.g., ``SELECT ... FOR UPDATE``) to prevent overselling.
2. **Cancelled Job Restocking**:
   If an approved job card is cancelled before parts are installed, verify that
   reserved or issued parts are automatically returned to available inventory.
3. **Immutable Financial Invoices**:
   Once an invoice is marked ``PAID``, verify that neither the invoice lines nor
   the underlying job card can be modified. Necessary corrections must be
   handled through formal credit notes or supplementary adjustments.
4. **Mileage Rollback Detection**:
   Reject job card intake if the entered odometer reading is lower than the
   vehicle's previous recorded mileage, unless explicitly flagged with an
   odometer replacement certification.

Related Topics
--------------

- :doc:`full_stack_projects`: Additional practice projects categorized by difficulty.
- :doc:`../system_analysis_and_design/software_requirements_specification`: Requirements engineering and verification criteria.
- :doc:`../system_analysis_and_design/system_design`: Service architecture, boundaries, and scalability patterns.
- :doc:`../backend/rest_api_design_patterns`: Best practices for REST API status codes, pagination, and error handling.
- :doc:`../backend/django/model_base`: Reusable base models with atomic version checks and soft-deletion policies.
- :doc:`../software_testing/user_acceptance_testing`: User acceptance testing frameworks and realistic scenario test designs.
