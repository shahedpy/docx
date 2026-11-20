.. _salon-management-system:

Salon and Beauty Parlour Management System
==========================================

.. figure:: assets/salon-management-system-architecture.svg
   :alt: Architectural diagram of a salon and beauty parlour management platform illustrating online bookings, multi-resource scheduling (stylist, service, chair), client formula cards, retail POS checkout, and staff commissions.
   :align: center
   :width: 100%
   :class: topic-infographic

   A comprehensive salon management platform coordinates customer self-service booking, tri-resource scheduling constraints, split-phase processing, client formula cards, and retail POS commissions.

Overview
--------

A Salon and Beauty Parlour Management System coordinates the front-of-house customer
experience and back-office operations for hair salons, day spas, aesthetic clinics,
nail bars, and luxury barber shops. While standard calendar tools schedule simple 1-on-1
meetings, personal care businesses operate under complex physical and temporal constraints
that require specialized multi-resource scheduling:

- **Tri-Resource Constraint Resolution**: A valid booking requires three concurrent
  assets: a specific **Service** (e.g., Balayage Hair Coloring), a **Qualified Stylist**
  certified in that technique, and a **Physical Station or Treatment Room** (e.g., Hair
  Styling Chair #4, Shampoo Wash Basin, or Esthetics Facial Suite).
- **Split-Phase Service Processing**: Unlike continuous appointments, many beauty
  treatments have built-in idle wait phases. For example, applying hair color requires
  30 minutes of active stylist labor, followed by 45 minutes of processing time (where
  the client sits under a heat lamp and the stylist is free), concluded by 30 minutes
  of washing and blow-drying. Modern systems interleave parallel services into this wait
  window to maximize chair revenue.
- **Client Beauty Dossiers and Formula Cards**: Stylists must track technical color
  formulas (e.g., *40ml 7N + 20ml 8G with 20-volume developer*), skin allergy patch test
  records, and before/after visit photo portfolios.
- **Unified Retail and Service POS**: Front-desk checkout combines service fees, take-home
  hair care retail products, direct stylist gratuity/tipping distributions, and tiered
  staff commission payroll calculations.

This blueprint guides software engineers in building a resilient salon operating system
that balances complex appointment mathematics with intuitive client booking interfaces.

Core System Architecture
------------------------

A production salon platform coordinates six primary functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Public Booking & Portal**
     - Customer self-service appointment scheduler, service catalog browsing, party size
       counters (adults/children), and deposit collection gateway.
     - ``ServiceCatalog``, ``ServiceCategory``, ``WebBooking``, ``BookingDeposit``
   * - **Tri-Resource Scheduler**
     - Resolve concurrent availability across Services, Staff Specialists, and Physical
       Station Chairs; allocate mandatory sanitization and buffer intervals.
     - ``StylistProfile``, ``SalonStation``, ``ResourceTripletLock``, ``BufferInterval``
   * - **Split-Phase Engine**
     - Model multi-phase services (Active Application &rarr; Processing Wait &rarr; Finishing)
       to enable interleaved appointment bookings during stylist downtime.
     - ``ServicePhase``, ``InterleavedSlot``, ``ProcessingTimer``, ``DryerStation``
   * - **Client Dossier & Formulas**
     - Record technical chemical color formulas, allergy patch test compliance logs,
       and chronological before-and-after client visit photo galleries.
     - ``ClientProfile``, ``ColorFormulaCard``, ``PatchTestLog``, ``VisitPhoto``
   * - **Retail POS & Commissions**
     - Single-ticket checkout combining services and retail hair products, direct tip
       allocation to staff, tiered service commissions, and booth rental billing.
     - ``SalonTicket``, ``RetailProduct``, ``StylistTip``, ``CommissionTier``, ``BoothRental``
   * - **Reminders & Retention**
     - Automated multi-channel confirmation and reminder dispatch (SMS/WhatsApp) 24h
       and 2h prior to appointments to eliminate costly salon no-shows.
     - ``AppointmentReminder``, ``SmsTemplate``, ``TwoWaySmsReply``, ``RetentionAudit``

Multi-Resource Scheduling Constraints
-------------------------------------

Booking an appointment in a beauty parlour requires verifying three distinct resource
calendars simultaneously:

.. code-block:: text

   ┌────────────────┐     ┌────────────────┐     ┌────────────────┐
   │ 1. The Service │  +  │ 2. The Stylist │  +  │ 3. The Station │  ==  Valid Booking Slot
   │ (e.g. Facial)  │     │ (Esthetician)  │     │ (Spa Room #2)  │
   └────────────────┘     └────────────────┘     └────────────────┘

1. **Service Parameters**: Defines base duration, required skill qualifications (e.g.,
   *Licensed Colorist*, *Nail Tech*), and mandatory cleanup buffer minutes (e.g., 10 minutes
   to sanitize the station between clients).
2. **Stylist Roster & Shifts**: Evaluates shift hours, planned meal breaks, vacation days,
   and skill capabilities. If a customer requests a chemical keratin blowout, only stylists
   tagged with the *Keratin Treatment* competency appear as available.
3. **Physical Station Availability**: Equipment is finite. A salon with 10 styling chairs
   may only possess 3 shampoo basins and 1 dedicated esthetician facial suite. A booking is
   rejected if no physical station is vacant, even if the requested stylist is free.

Split-Phase Scheduling and Interleaved Bookings
-----------------------------------------------

Traditional scheduling blocks a stylist for an entire 105-minute window for a hair color
treatment. In high-efficiency salons, services are broken into discrete operational phases:

.. code-block:: text

   Client A (Balayage Color):
   [ Phase 1: Apply (30m) ] ──> [ Phase 2: Processing Wait (45m) ] ──> [ Phase 3: Wash & Style (30m) ]
   (Stylist Busy / Chair 1)       (Stylist FREE / Heat Lamp Area)       (Stylist Busy / Chair 1)
                                             │
                                             ▼
                                  Client B (Men's Haircut):
                                  [ Full Service (30 mins) ]
                                  (Stylist Busy / Chair 2)

By tracking when the stylist's active presence is required, the scheduling algorithm
interleaves Client B's haircut into Client A's chemical processing downtime. This doubles
stylist productivity and chair revenue without delaying either client.

Client Beauty Dossier, Formula Cards, and Safety Compliance
-----------------------------------------------------------

Client loyalty in the beauty industry depends heavily on consistency and safety:

- **Technical Formula Cards**: Every color treatment, chemical perm, or lash extension
  is recorded with technical precision:

  .. code-block:: text

     Date: 2023-11-14 | Stylist: Elena Rostova
     Root Touch-Up: Wella Koleston 30g 6/0 + 15g 6/71 with 45g 20-Vol Developer (35 mins)
     Glaze / Toner: Redken Shades EQ 09V + 09B with Processing Solution (15 mins)
     Notes: Client sensitive on nape; use organic barrier cream.

- **Mandatory Allergy Patch Test Logging**: International cosmetic regulations mandate
  a 48-hour skin allergy patch test prior to applying permanent hair dyes or chemical
  brow tints. The system logs patch test dates and results. If an unverified client attempts
  to book a high-risk chemical service, the booking engine flags a compliance warning.
- **Before-and-After Visit Portfolios**: Stylists upload high-resolution photos directly
  from mobile tablets at the station, establishing a visual archive of hair health and
  styling transformations over time.

Retail Point of Sale (POS), Tips, and Staff Commissions
-------------------------------------------------------

Salon revenue models blend service labor with high-margin retail product sales:

- **Combined Single-Ticket Checkout**: At the reception desk, the cashier pulls up the
  appointment ticket (e.g., $180 Balayage) and scans retail take-home items (e.g., $32 Purple
  Shampoo, $28 Heat Protectant Spray) onto a single itemized receipt.
- **Stylist Gratuity / Tipping Distribution**: When a client pays by card and leaves a 20%
  tip, the POS calculates the gratuity and assigns it directly to the performing stylist's
  daily tip ledger, supporting cash-out at end-of-shift or payroll direct deposit.
- **Commission vs. Booth Rental Remuneration**:

  - *Commission Employees*: Earn a base wage plus a percentage of service revenue (e.g.,
    45% on services) and a retail product sales commission (e.g., 10% on hair care products sold).
  - *Booth Renters (Independent Contractors)*: Pay a fixed weekly chair fee (e.g., $350/week)
    to the salon owner, retaining 100% of their service revenue while using the salon's booking
    calendar and reception amenities.

Automated Multi-Channel Reminders to Eliminate No-Shows
-------------------------------------------------------

Salon profitability is severely impacted by empty chairs:

- **Upfront Card Holds and Deposits**: The web portal captures credit card details or
  requires a 20% booking deposit during online reservation to guarantee attendance.
- **Interactive Two-Way SMS / WhatsApp Alerts**: Automated workers send an interactive
  reminder 24 hours prior to the appointment:
  *"Hi Sarah, your appointment with Elena is tomorrow at 2:00 PM. Reply YES to confirm or CANCEL to reschedule."*
  An incoming reply of `YES` updates the appointment status to ``CONFIRMED`` on the floor
  reception calendar instantly.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the salon management domain:

.. code-block:: sql

   -- Salon Services and Categories
   CREATE TABLE service_categories (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Hair Coloring, Haircuts, Nails, Esthetics
       display_order INT NOT NULL DEFAULT 0
   );

   CREATE TABLE salon_services (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       category_id UUID NOT NULL REFERENCES service_categories(id),
       name VARCHAR(150) NOT NULL,
       description TEXT,
       base_price NUMERIC(10, 2) NOT NULL,
       total_duration_minutes INT NOT NULL, -- Total appointment length
       active_work_minutes INT NOT NULL,    -- Stylist hands-on time
       processing_wait_minutes INT NOT NULL DEFAULT 0, -- Client wait time
       buffer_cleanup_minutes INT NOT NULL DEFAULT 10,  -- Station sanitization
       requires_patch_test BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Physical Stations and Equipment
   CREATE TABLE salon_stations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Chair #1, Shampoo Bowl #2, Facial Suite
       station_type VARCHAR(50) NOT NULL CHECK (station_type IN ('STYLING_CHAIR', 'SHAMPOO_BOWL', 'NAIL_DESK', 'SPA_ROOM')),
       is_active BOOLEAN NOT NULL DEFAULT TRUE
   );

   -- Stylists and Staff Specialists
   CREATE TABLE stylists (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL REFERENCES auth_users(id),
       display_name VARCHAR(100) NOT NULL,
       title VARCHAR(100) NOT NULL, -- e.g., Master Colorist, Senior Stylist
       employment_type VARCHAR(30) NOT NULL DEFAULT 'COMMISSION' CHECK (employment_type IN ('COMMISSION', 'HOURLY', 'BOOTH_RENTER')),
       service_commission_rate NUMERIC(5, 2) NOT NULL DEFAULT 45.00,
       retail_commission_rate NUMERIC(5, 2) NOT NULL DEFAULT 10.00,
       bio TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE stylist_competencies (
       stylist_id UUID NOT NULL REFERENCES stylists(id) ON DELETE CASCADE,
       service_id UUID NOT NULL REFERENCES salon_services(id) ON DELETE CASCADE,
       PRIMARY KEY (stylist_id, service_id)
   );

   -- Clients and Beauty Dossier
   CREATE TABLE clients (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       first_name VARCHAR(100) NOT NULL,
       last_name VARCHAR(100) NOT NULL,
       email VARCHAR(255),
       phone VARCHAR(50) NOT NULL UNIQUE,
       preferred_stylist_id UUID REFERENCES stylists(id),
       allergies_and_sensitivities TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE patch_test_logs (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
       service_category VARCHAR(100) NOT NULL,
       tested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       result VARCHAR(20) NOT NULL CHECK (result IN ('PASSED', 'FAILED', 'PENDING')),
       verified_by_stylist_id UUID NOT NULL REFERENCES stylists(id)
   );

   CREATE TABLE client_formula_cards (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
       stylist_id UUID NOT NULL REFERENCES stylists(id),
       formula_text TEXT NOT NULL,
       processing_time_minutes INT,
       notes TEXT,
       recorded_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Appointments and Multi-Resource Allocation
   CREATE TABLE appointments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES clients(id),
       stylist_id UUID NOT NULL REFERENCES stylists(id),
       service_id UUID NOT NULL REFERENCES salon_services(id),
       station_id UUID NOT NULL REFERENCES salon_stations(id),
       scheduled_start TIMESTAMPTZ NOT NULL,
       scheduled_end TIMESTAMPTZ NOT NULL,
       adults_count INT NOT NULL DEFAULT 1,
       children_count INT NOT NULL DEFAULT 0,
       status VARCHAR(30) NOT NULL DEFAULT 'BOOKED'
           CHECK (status IN ('BOOKED', 'CONFIRMED', 'ARRIVED', 'IN_SERVICE', 'COMPLETED', 'NO_SHOW', 'CANCELLED')),
       deposit_paid NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_stylist_slot UNIQUE (stylist_id, scheduled_start),
       CONSTRAINT uq_station_slot UNIQUE (station_id, scheduled_start)
   );

   -- Retail POS and Checkout
   CREATE TABLE pos_checkout_tickets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       appointment_id UUID REFERENCES appointments(id),
       client_id UUID NOT NULL REFERENCES clients(id),
       stylist_id UUID NOT NULL REFERENCES stylists(id),
       subtotal NUMERIC(10, 2) NOT NULL,
       tax_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       tip_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       total_charged NUMERIC(10, 2) NOT NULL,
       payment_method VARCHAR(30) NOT NULL CHECK (payment_method IN ('CASH', 'CREDIT_CARD', 'GIFT_CARD', 'SPLIT')),
       settled_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A salon management backend exposes the following primary endpoints:

.. list-table:: Primary Salon REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/public/services``
     - List active services, categories, pricing, and durations.
   * - ``GET``
     - ``/api/v1/public/availability``
     - Tri-resource availability search (Service + Stylist + Station) for a date.
   * - ``POST``
     - ``/api/v1/public/bookings/reserve``
     - Acquire a temporary distributed lock on an appointment slot.
   * - ``POST``
     - ``/api/v1/public/bookings/confirm``
     - Charge deposit and transition appointment to ``BOOKED`` state.
   * - ``GET``
     - ``/api/v1/clients/{id}/formula-cards``
     - Retrieve historical hair color formulas and patch test compliance log.
   * - ``POST``
     - ``/api/v1/clients/{id}/formula-cards``
     - Record new technical formula card entry upon service completion.
   * - ``POST``
     - ``/api/v1/pos/tickets/checkout``
     - Process combined service and retail checkout with stylist tip allocation.
   * - ``POST``
     - ``/webhooks/sms/replies``
     - Process incoming customer SMS responses (``YES`` updates status to ``CONFIRMED``).

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Public Booking Portal, Service Catalog, and Calendar Scheduler
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Service catalog with category organization, pricing, and base durations.
2. Stylist roster setup with working shift hours and break intervals.
3. Interactive public self-booking widget with date and time picker.
4. Reception floor calendar visualization displaying daily stylist columns.
5. Basic appointment confirmation emails and walk-in queue entry.

Stage 2: Tri-Resource Constraint Resolver, Split-Phase Booking, and Formulas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Physical station management (styling chairs, shampoo wash basins, treatment rooms).
2. Multi-resource constraint resolver validating Service + Stylist + Station availability.
3. Split-phase service configuration (Active &rarr; Processing Wait &rarr; Finish).
4. Interleaved scheduling engine booking short haircuts during chemical processing windows.
5. Client beauty dossier with technical color formula cards and photo uploads.

Stage 3: Retail POS Checkout, Stylist Commissions, and Automated SMS Alerts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Combined POS register billing services and retail hair care inventory.
2. Direct stylist gratuity/tip distribution and commission payroll calculation.
3. Patch test compliance validation interceptor for high-risk chemical services.
4. Automated 24h and 2h SMS/WhatsApp reminder notifications with two-way reply parsing.
5. Salon performance reporting: chair utilization rates, average ticket size, and rebooking velocity.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a salon management implementation, test these critical operational constraints:

1. **Station Resource Collision Guard**:
   Simulate two stylists attempting to schedule clients for a facial at the same hour
   when only one dedicated Esthetics Room exists. The scheduler must reject the second
   booking with a resource collision warning, even though both stylists are on shift.
2. **Interleaved Split-Phase Overlap Prevention**:
   Verify that an interleaved haircut booked during Client A's chemical processing phase
   cannot exceed the processing duration (e.g., attempting to book a 60-minute haircut
   during a 45-minute color processing wait must be disallowed).
3. **Mandatory Patch Test Expiration Gate**:
   Attempt to book a permanent chemical coloring service for a client whose last recorded
   skin patch test is older than 6 months or missing. The booking API must require a
   mandatory patch test acknowledgment or prompt a preliminary 48-hour screening appointment.
4. **Independent Stylist Tip and Commission Allocation**:
   Verify that when a client checks out with multiple services performed by different staff
   (e.g., Haircut by Stylist A, Pedicure by Stylist B), tips and commission splits are
   prorated precisely to each respective technician's payroll ledger.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`clinic_management_system`: Outpatient appointment scheduling, provider rosters, and EMR records.
- :doc:`restaurant_pos_system`: Table floor plans, modifiers, and high-throughput POS checkout.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, data privacy, and payment security.
- :doc:`../software_testing/api_testing/index`: Functional and concurrency test suites for booking APIs.

