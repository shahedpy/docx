.. _customer-relationship-management-system:

Customer Relationship Management (CRM) and Sales Operations Platform
=====================================================================

.. figure:: assets/customer-relationship-management-architecture.svg
   :alt: Architectural diagram of a customer relationship management and sales operations platform illustrating lead conversion funnels, proposal-to-invoice workflows, 360-degree customer dossiers, and support helpdesk ticketing.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise CRM platform unifies lead qualification funnels, digital proposal e-signatures, multi-currency invoicing, 360-degree customer dossiers, and SLA-driven support helpdesks.

Overview
--------

A Customer Relationship Management (CRM) and Sales Operations Platform coordinates the complete
revenue lifecycle of modern businesses—from initial prospect discovery and lead nurturing to
formal quotation, client contract sign-off, billing, and post-sales support ticketing. While a
standalone project management tool focuses on task execution, a sales-oriented CRM coordinates
commercial realization: turning unqualified prospects into paying accounts and managing recurring
customer relationships over years.

Building a production-ready CRM requires solving intricate business process and data modeling
challenges:

- **Atomic Lead Conversion**: Ingesting leads from inbound web forms and email parsers, tracking
  qualification milestones, and executing atomic conversions that spawn a Customer Account,
  a Primary Contact, and a Pipeline Deal while preserving historical correspondence notes.
- **Proposal-to-Invoice Lifecycle**: Drafting rich commercial proposals and price estimates,
  exposing secure tokenized portals for client e-signatures, and automatically converting accepted
  quotes into official tax invoices.
- **Financial Settlement and Billing Health**: Managing invoice aging categories (*Draft*, *Sent*,
  *Unpaid*, *Partially Paid*, *Overdue*, *Paid*), tracking past-due balances, and generating
  automated payment reminder dunning notifications.
- **Recurring Subscriptions and Billable Expenses**: Administering recurring retainer agreements
  with scheduled invoice generation and re-billing incurred project expenses directly to client
  ledgers.
- **Support Helpdesk with SLA Timers**: Managing multi-channel customer inquiries with priority
  queues (*Low*, *Normal*, *High*, *Urgent*), response deadline countdowns, breach escalations,
  and self-service knowledge base deflection.
- **Dual-Audience Access Governance**: Isolating internal sales reps and account managers from
  external client contacts accessing self-service proposal acceptance and invoice checkout portals.

This blueprint guides software engineers in building an enterprise-grade sales operations platform
that unifies front-line sales velocity with back-office financial compliance.

Core System Architecture
------------------------

A production CRM and sales operations suite coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Lead Funnel & Pipeline**
     - Capture inbound leads, manage stage progression (*Raw*, *Contacted*, *Qualified*, *Lost*),
       and execute atomic conversion into Customer Accounts.
     - ``Lead``, ``LeadSource``, ``LeadStatus``, ``ConversionMapping``, ``SalesPipeline``
   * - **Customer 360 & Contacts**
     - Maintain customer company profiles, associate multiple individual contacts, record
       omnichannel activity logs, and track account contracts.
     - ``CustomerAccount``, ``Contact``, ``ActivityLog``, ``Contract``, ``AccountNote``
   * - **Proposals & Estimates**
     - Compose formatted sales proposals, generate multi-item cost estimates, handle client
       e-signatures, and track proposal revision states.
     - ``Proposal``, ``Estimate``, ``EstimateItem``, ``DigitalSignature``, ``ClientRevision``
   * - **Invoicing & Subscriptions**
     - Generate official tax invoices, record partial payments, administer recurring subscription
       schedules, and allocate billable client expenses.
     - ``Invoice``, ``InvoiceLineItem``, ``PaymentReceipt``, ``SubscriptionPlan``, ``Expense``
   * - **Support Helpdesk & SLAs**
     - Ingest customer support tickets, enforce response/resolution SLA countdown timers,
       route by priority tier, and publish knowledge base articles.
     - ``Ticket``, ``TicketReply``, ``SlaPolicy``, ``EscalationRule``, ``KnowledgeArticle``
   * - **Task & Productivity Hub**
     - Organize staff to-do items, reminders, scheduled client phone calls, internal
       announcements, and audit activity feeds.
     - ``StaffTask``, ``TaskReminder``, ``ActivityAudit``, ``Announcement``, ``CalendarEvent``

Atomic Lead-to-Customer Conversion Pipeline
-------------------------------------------

The transition from a speculative sales lead to an established paying customer requires strict
transactional integrity:

.. list-table:: Lead Qualification Lifecycle States
   :header-rows: 1
   :widths: 20 40 40

   * - Lead State
     - Sales Rep Responsibilities
     - System Actions & Validations
   * - **Raw / Inbound**
     - Ingested via marketing website webhook, email parser, or cold outreach list.
     - Deduplication check on email domain and phone number; auto-assign to sales rep.
   * - **Contacted**
     - Sales rep logs outreach calls, meetings, or qualifying emails.
     - Appends chronological event to lead activity timeline; schedules follow-up reminder.
   * - **Qualified**
     - Prospect confirms budget, decision authority, need, and buying timeline (BANT).
     - Unlocks the **Convert to Customer** action on the rep dashboard.
   * - **Converted**
     - Lead entity is archived into a permanent converted state.
     - Atomically creates a ``customers`` company account, creates a ``contacts`` person record,
       and optionally creates an open sales opportunity deal.
   * - **Lost**
     - Prospect declines engagement, chooses a competitor, or becomes unresponsive.
     - Requires logging a structured loss reason (*Price*, *Feature Gap*, *No Budget*) for sales analytics.

Atomic Database Conversion Transaction
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a sales representative triggers lead conversion, the application executes an atomic
PostgreSQL transaction:

.. code-block:: sql

   BEGIN;

   -- 1. Create the permanent Customer Account
   INSERT INTO customers (company_name, phone, website, billing_country, created_by)
   VALUES (:company_name, :phone, :website, :country, :staff_id)
   RETURNING id INTO :customer_id;

   -- 2. Create the Primary Contact associated with the Customer
   INSERT INTO contacts (customer_id, first_name, last_name, email, phone, is_primary)
   VALUES (:customer_id, :first_name, :last_name, :email, :phone, TRUE);

   -- 3. Transition lead state and link back to customer record
   UPDATE leads
   SET status = 'CONVERTED',
       customer_id = :customer_id,
       converted_at = CURRENT_TIMESTAMP
   WHERE id = :lead_id;

   -- 4. Re-parent historical call notes and activity logs to the new Customer
   UPDATE activity_logs
   SET customer_id = :customer_id
   WHERE lead_id = :lead_id;

   COMMIT;

Proposal, Estimate, and Contract State Machine
----------------------------------------------

Before an invoice is created, sales teams issue Estimates (pricing breakdowns) and Proposals
(detailed commercial statements of work):

- **Estimate State Machine**:

  .. code-block:: text

     Draft ──> Sent ──> Open (Client Viewed) ──> Accepted (E-Signed) ──> Invoiced
                 │                              │
                 └──> Expired (Past Date)       └──> Declined

- **Cryptographic E-Signatures**:
  When a client accesses their private proposal URL (e.g. ``/portal/proposals/{token}``),
  the system renders an interactive approval screen. Upon signing, the browser captures the
  base64 vector signature, signer IP address, timestamp, and user-agent string. A background
  worker compiles an immutable, digitally sealed PDF archive to Amazon S3.
- **One-Click Invoice Conversion**:
  Upon client acceptance, the system automatically duplicates all estimate line items, tax rates,
  and discounts into an official ``invoices`` record with status ``UNPAID``, sending an
  automated notification with a direct checkout link to the customer.

Invoicing, Aging Categories, and Subscriptions
----------------------------------------------

A resilient billing engine maintains strict separation between commercial quotes and legal
general ledger invoices:

- **Invoice Aging Tracking**:
  Daily cron workers recalculate invoice health buckets based on ``due_date``:

  - *Current / Outstanding*: ``due_date >= CURRENT_DATE`` and ``status = 'UNPAID'``;
  - *Past Due / Overdue*: ``due_date < CURRENT_DATE`` and ``status = 'UNPAID'``;
  - *Settled / Paid*: ``paid_amount >= total_amount``.

- **Multi-Tier Overdue Dunning Schedules**:
  When invoices remain unpaid past their due date, the billing scheduler enforces tiered collection rules:

  - *1–30 Days Past Due*: Automated polite email reminder dispatched to client billing contacts with direct checkout links;
  - *31–60 Days Past Due*: Automated secondary notice applying configured late penalty interest surcharges;
  - *61–90 Days Past Due*: Automated SMS alert sent to primary client contact; an urgent follow-up task is auto-assigned to the account manager;
  - *90+ Days Past Due*: Triggers high-priority red alert badges on executive dashboards (e.g. ``OVER DUE INVOICES (INV-2) - 1,274 days overdue``), places customer account on credit hold, and schedules legal collection review.

- **Real-Time Cashflow & Revenue Velocity**:
  Executive dashboards synthesize operational financial health across incoming and outgoing capital:

  - *Net Cashflow*: Continuous calculation reconciling total incoming client receipts against outgoing operational expenses:

    .. math::

       \text{Net Cashflow} = \sum \text{Incoming Client Payments} - \sum \text{Outgoing Operational Expenses}

  - *Weekly Gain & Return Trajectory*: Tracking 7-day velocity metrics, monthly revenue returns, and annualized return on investment (ROI) against budgeted fiscal targets;
  - *Multi-Currency Localization*: Storing monetary values in integer base subunits while dynamically formatting client-facing representations across international currencies (e.g., Indian Rupee `₹`, US Dollar `$`, British Pound `£`, Euro `€`).

- **Partial Payment Handling**:
  If a customer submits a partial installment, the invoice status transitions to ``PARTIALLY_PAID``,
  recording a receipt in the `payments` ledger while decrementing the remaining balance due.
- **Automated Recurring Subscriptions**:
  For monthly retainers or software subscriptions, a BullMQ queue schedules cron jobs:
  three days prior to the billing cycle, the system generates the recurring invoice, applies
  configured discounts, and attempts automated charge processing via Stripe or PayPal customer tokens.

Staff Activity Timeline and Security Audit Stream
-------------------------------------------------

Enterprise governance mandates real-time visibility into staff interactions and privileged operations:

- **Chronological Activity Timeline**: The executive dashboard maintains a persistent vertical activity
  stream capturing security and operational events (e.g. *"Administrator logged in the system at 02 Nov 2021 1:20:00 PM"*).
- **Audit Logging for Compliance**: Every entity conversion, manual invoice status override, customer export,
  and authentication event writes an immutable audit record containing staff ID, IP address, user-agent string,
  and state diff payload.

Support Helpdesk, Priority Tiers, and SLA Timers
------------------------------------------------

Customer retention depends on post-sales service delivery:

.. list-table:: Helpdesk SLA Resolution Policies
   :header-rows: 1
   :widths: 20 25 25 30

   * - Priority Tier
     - First Response Target
     - Final Resolution Target
     - Automated Escalation Path
   * - **Urgent**
     - Under 30 minutes
     - Under 4 hours
     - Instant SMS/Slack alert to on-duty support lead; reassignment if untouched at 2 hours.
   * - **High**
     - Under 2 hours
     - Under 12 hours
     - Email alert to department queue; supervisor ping at 8 hours.
   * - **Normal**
     - Under 8 hours
     - Under 48 hours
     - Standard ticket distribution round-robin.
   * - **Low**
     - Under 24 hours
     - Under 5 business days
     - Backlog triage queue.

- **Knowledge Base Deflection**: When a client types a ticket subject in the portal, the
  composer executes real-time full-text search against ``knowledge_articles``, presenting
  suggested solutions before the ticket is formally submitted.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the CRM and sales operations domain:

.. code-block:: sql

   -- Internal Staff Users and Sales Agents
   CREATE TABLE staff_users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       email VARCHAR(255) NOT NULL UNIQUE,
       full_name VARCHAR(100) NOT NULL,
       role VARCHAR(30) NOT NULL DEFAULT 'SALES_REP' CHECK (role IN ('ADMIN', 'SALES_MANAGER', 'SALES_REP', 'SUPPORT_AGENT')),
       is_active BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Inbound Sales Leads
   CREATE TABLE leads (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       company_name VARCHAR(120),
       email VARCHAR(255) NOT NULL,
       phone VARCHAR(40),
       source VARCHAR(50) NOT NULL DEFAULT 'WEB_FORM', -- WEB_FORM, EMAIL, REFERRAL, OUTREACH
       status VARCHAR(30) NOT NULL DEFAULT 'RAW' CHECK (status IN ('RAW', 'CONTACTED', 'QUALIFIED', 'CONVERTED', 'LOST')),
       assigned_staff_id UUID REFERENCES staff_users(id) ON DELETE SET NULL,
       customer_id UUID, -- populated upon conversion
       loss_reason TEXT,
       converted_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_leads_status_assigned ON leads(status, assigned_staff_id);

   -- Customer Accounts (Companies / Organizations)
   CREATE TABLE customers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_name VARCHAR(150) NOT NULL,
       phone VARCHAR(40),
       website TEXT,
       vat_number VARCHAR(50),
       billing_address TEXT,
       billing_city VARCHAR(80),
       billing_country VARCHAR(60),
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       created_by UUID REFERENCES staff_users(id) ON DELETE SET NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Customer Contacts (Individual Persons within an Account)
   CREATE TABLE contacts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       customer_id UUID NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
       first_name VARCHAR(60) NOT NULL,
       last_name VARCHAR(60) NOT NULL,
       email VARCHAR(255) NOT NULL UNIQUE,
       phone VARCHAR(40),
       position_title VARCHAR(80),
       is_primary BOOLEAN NOT NULL DEFAULT FALSE,
       portal_access_enabled BOOLEAN NOT NULL DEFAULT FALSE,
       password_hash VARCHAR(255),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Proposals and Formal Statements of Work
   CREATE TABLE proposals (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       subject VARCHAR(200) NOT NULL,
       customer_id UUID REFERENCES customers(id) ON DELETE CASCADE,
       lead_id UUID REFERENCES leads(id) ON DELETE SET NULL,
       total_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       status VARCHAR(20) NOT NULL DEFAULT 'DRAFT' CHECK (status IN ('DRAFT', 'SENT', 'OPEN', 'REVISED', 'DECLINED', 'ACCEPTED')),
       access_token VARCHAR(64) NOT NULL UNIQUE,
       expires_at DATE,
       signature_data_url TEXT,
       signed_at TIMESTAMPTZ,
       signer_ip VARCHAR(45),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Invoices and Billing Records
   CREATE TABLE invoices (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_number VARCHAR(50) NOT NULL UNIQUE, -- e.g. INV-2024-0012
       customer_id UUID NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
       issue_date DATE NOT NULL DEFAULT CURRENT_DATE,
       due_date DATE NOT NULL,
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       subtotal_amount NUMERIC(12, 2) NOT NULL,
       tax_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       discount_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       total_amount NUMERIC(12, 2) NOT NULL,
       paid_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       status VARCHAR(20) NOT NULL DEFAULT 'UNPAID' CHECK (status IN ('DRAFT', 'SENT', 'UNPAID', 'PARTIALLY_PAID', 'OVERDUE', 'PAID')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_invoices_customer_status ON invoices(customer_id, status, due_date);

   -- Invoice Line Items
   CREATE TABLE invoice_items (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_id UUID NOT NULL REFERENCES invoices(id) ON DELETE CASCADE,
       description TEXT NOT NULL,
       quantity NUMERIC(10, 2) NOT NULL DEFAULT 1.00,
       unit_price NUMERIC(12, 2) NOT NULL,
       tax_rate NUMERIC(5, 2) NOT NULL DEFAULT 0.00,
       total_item_amount NUMERIC(12, 2) NOT NULL
   );

   -- Payment Receipts Ledger
   CREATE TABLE invoice_payments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       invoice_id UUID NOT NULL REFERENCES invoices(id) ON DELETE CASCADE,
       payment_date DATE NOT NULL DEFAULT CURRENT_DATE,
       amount NUMERIC(12, 2) NOT NULL,
       payment_method VARCHAR(40) NOT NULL, -- STRIPE, PAYPAL, BANK_TRANSFER, CASH
       transaction_reference VARCHAR(100),
       recorded_by UUID REFERENCES staff_users(id) ON DELETE SET NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Support Helpdesk Tickets
   CREATE TABLE support_tickets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       ticket_code VARCHAR(30) NOT NULL UNIQUE, -- e.g. TIK-89214
       customer_id UUID NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
       contact_id UUID REFERENCES contacts(id) ON DELETE SET NULL,
       subject VARCHAR(200) NOT NULL,
       department VARCHAR(50) NOT NULL DEFAULT 'GENERAL',
       priority VARCHAR(20) NOT NULL DEFAULT 'NORMAL' CHECK (priority IN ('LOW', 'NORMAL', 'HIGH', 'URGENT')),
       status VARCHAR(20) NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'IN_PROGRESS', 'ANSWERED', 'CLOSED')),
       assigned_staff_id UUID REFERENCES staff_users(id) ON DELETE SET NULL,
       first_response_due_at TIMESTAMPTZ NOT NULL,
       resolution_due_at TIMESTAMPTZ NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_tickets_sla ON support_tickets(status, priority, resolution_due_at);

   -- Staff Activity Timeline and Security Audit Stream
   CREATE TABLE audit_activity_logs (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       staff_id UUID REFERENCES staff_users(id) ON DELETE SET NULL,
       action_type VARCHAR(50) NOT NULL, -- LOGIN, LOGOUT, LEAD_CONVERTED, INVOICE_VOIDED, EXPORT
       description TEXT NOT NULL,
       ip_address VARCHAR(45) NOT NULL,
       user_agent TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_audit_staff_created ON audit_activity_logs(staff_id, created_at DESC);

Core REST API Endpoints
-----------------------

A sales operations and CRM backend exposes the following primary endpoints:

.. list-table:: Primary CRM REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/leads``
     - Retrieve sales leads filtered by pipeline status, source, or assigned agent.
   * - ``POST``
     - ``/api/v1/leads/{id}/convert``
     - Execute atomic transition: spawns Customer Account, Primary Contact, and Deal.
   * - ``POST``
     - ``/api/v1/proposals``
     - Draft a multi-item proposal and generate a tokenized client signing URL.
   * - ``POST``
     - ``/api/v1/portal/proposals/{token}/accept``
     - External client e-signs proposal, triggering automatic Invoice generation.
   * - ``GET``
     - ``/api/v1/invoices/overview``
     - Fetch financial summary cards (*Outstanding*, *Past Due*, *Paid totals*).
   * - ``GET``
     - ``/api/v1/finance/cashflow-summary``
     - Compute real-time Net Cashflow, incoming receipts, outgoing expenses, and weekly gains.
   * - ``POST``
     - ``/api/v1/invoices/{id}/dunning-notice``
     - Trigger manual or automated overdue dunning reminder with late penalty updates.
   * - ``GET``
     - ``/api/v1/audit/activity-stream``
     - Retrieve chronological staff authentication events and entity mutation audit trail.
   * - ``POST``
     - ``/api/v1/invoices/{id}/payments``
     - Record a full or partial invoice payment with automatic status updating.
   * - ``POST``
     - ``/api/v1/subscriptions/run-billing``
     - Trigger scheduled BullMQ cron worker generating recurring retainer invoices.
   * - ``POST``
     - ``/api/v1/tickets``
     - Ingest customer support ticket with priority and SLA target calculation.
   * - ``POST``
     - ``/api/v1/tickets/{id}/replies``
     - Staff agent submits ticket response, stopping the First Response SLA clock.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Lead Pipeline, Customer Dossier, and Contact Registry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Staff authentication with role-based access control (*Admin*, *Manager*, *Sales Rep*, *Support*).
2. Lead management workspace with Kanban stage dragging (*Raw*, *Contacted*, *Qualified*, *Lost*).
3. Atomic lead-to-customer conversion transaction linking accounts and contacts.
4. Customer 360 view with chronological activity notes, phone call logs, and attachments.
5. Inbound lead capture webhook receiver for marketing landing page forms.

Stage 2: Proposals, E-Signatures, Invoicing, and Payment Checkout
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Proposal and estimate builder with configurable line items, quantities, and sales tax.
2. Tokenized external client portal for online proposal viewing and canvas e-signature capture.
3. Automated conversion of accepted estimates into official tax invoices.
4. Invoicing dashboard with age-based categorization (*Draft*, *Sent*, *Unpaid*, *Overdue*, *Paid*).
5. Stripe / PayPal payment checkout webhook receiver updating invoice balance atomically.

Stage 3: Support Helpdesk, SLA Escalation, Subscriptions, and Analytics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Support ticketing queue with priority routing (*Low*, *Normal*, *High*, *Urgent*).
2. Redis-backed SLA resolution countdown timers with automated supervisor escalation triggers.
3. Recurring subscription billing engine with automated invoice dispatch via BullMQ.
4. Billable project expenses recording and invoice replenishment.
5. Executive sales dashboard with lead conversion rates, revenue graphs, and agent scorecards.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a CRM implementation, test these mission-critical operational behaviors:

1. **Duplicate Lead Conversion Race Condition**:
   Simulate two sales reps simultaneously clicking "Convert to Customer" on the same lead.
   The database transaction must enforce row-level locking (``SELECT ... FOR UPDATE``) on the lead
   row, rejecting the second request with a 409 Conflict once the status has transitioned to ``CONVERTED``.
2. **Double-Payment Webhook Reconciliation**:
   Simulate a customer paying an invoice online via Stripe webhook while an office accountant
   simultaneously records a bank transfer for the same invoice. The application must lock the
   invoice record atomically to prevent decrementing the ``paid_amount`` below zero or
   over-crediting the customer account balance.
3. **SLA Timer Drift Across Daylight Savings and Timezones**:
   Verify that ticket response deadlines (e.g., "Respond within 4 hours") calculate SLA targets
   using UTC timestamps and respect institutional working hour calendars (e.g. 9 AM - 5 PM
   business days) rather than raw wall-clock time.
4. **Immutable Invoice Locking Post-Settlement**:
   Verify that once an invoice reaches ``PAID`` status, subsequent ``PUT`` or ``DELETE`` operations
   attempting to modify line item quantities or prices are rejected with ``403 Forbidden`` to
   comply with accounting and audit standards. Credit notes must be issued for adjustments.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`project_management_system`: Project delivery, task Kanban boards, and billable timesheets.
- :doc:`enterprise_resource_planning_system`: General ledger, warehouse inventory, and payroll ERP.
- :doc:`email_and_sms_marketing_platform`: Email campaigns, SMS broadcasts, and contact lists.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, cryptographic signatures, and payment security.

