.. _freelance-marketplace-portal:

Freelance Marketplace and Talent Portal
=======================================

.. figure:: assets/freelance-marketplace-portal-architecture.svg
   :alt: Architectural diagram of a freelance marketplace and talent portal illustrating packaged gigs, custom job briefs, proposal bidding, milestone escrow lifecycle, double-blind reviews, and payout ledgers.
   :align: center
   :width: 100%
   :class: topic-infographic

   A two-sided marketplace balances competitive proposal bidding, packaged service gigs, milestone escrow, and double-blind reputation.

Overview
--------

A Freelance Marketplace and Talent Portal connects employers and business
clients (buyers) seeking professional services with independent contractors,
freelancers, and digital agencies (sellers). Platforms such as Upwork, Fiverr,
and Freelancer operate as two-sided multi-vendor ecosystems that govern talent
discovery, contract formation, financial escrow custody, deliverable verification,
and double-blind reputation management.

This project blueprint guides full-stack engineers in designing and building a
comprehensive freelance services platform. It exercises advanced multi-tenant
authorization, dual transaction models (fixed-price milestone escrow vs.
instant packaged service gigs), financial ledger accounting, and anti-fraud
safeguards.

Core System Architecture
------------------------

A production-grade talent portal coordinates seven interlocking domain modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Talent & Service Catalog**
     - Showcase packaged service tiers (Basic, Standard, Premium) and organize
       talent by skill taxonomy (Web, Mobile, UI/UX, SEO, Writing).
     - ``Gig``, ``GigPackage``, ``SkillTag``, ``PortfolioItem``
   * - **Job Postings & RFPs**
     - Enable clients to publish custom job briefs with budgets, project scopes,
       deliverables, and required freelancer skill qualifications.
     - ``JobPost``, ``JobCategory``, ``JobAttachment``, ``ScreeningQuestion``
   * - **Bidding & Proposals**
     - Allow freelancers to submit competitive proposals with cover letters,
       custom milestone estimates, delivery ETAs, and portfolio samples.
     - ``Proposal``, ``ProposalMilestone``, ``ClientInterview``
   * - **Milestone Escrow Engine**
     - Hold client funds securely in platform escrow before work begins and
       govern release upon deliverable inspection and acceptance.
     - ``Contract``, ``EscrowMilestone``, ``Deliverable``, ``Dispute``
   * - **Contract Workspace & Messaging**
     - Provide authenticated communication rooms for active contracts, work-in-progress
       logs, deliverable uploads, and revision requests.
     - ``ContractRoom``, ``ContractMessage``, ``WorkSubmission``
   * - **Double-Blind Reputation**
     - Collect mutual performance reviews revealed simultaneously to prevent
       retaliatory feedback and compute rolling Job Success Scores (JSS).
     - ``Review``, ``FeedbackMetric``, ``JobSuccessScore``
   * - **Wallet, Fee & Payout Ledger**
     - Deduct platform service commissions (take-rate), maintain multi-currency
       balances, and execute withdrawals via payment gateways.
     - ``WalletAccount``, ``LedgerEntry``, ``PayoutMethod``, ``TaxForm``

Dual Engagement Models
----------------------

A robust freelance portal supports two complementary commercial workflows:

1. **Packaged Service Gigs (Productized Services)**:

   - Sellers create standardized offerings (such as "Full-Stack REST API in Go").
   - Structured into three tiers: **Basic**, **Standard**, and **Premium**, each
     specifying exact price points, delivery turnaround (days), revision counts,
     and feature checklists.
   - Buyers can order directly via checkout without drafting an RFP.

2. **Custom Job Posts and Proposal Bidding (Reverse Auction)**:

   - Buyers post bespoke requirements (such as "Migrate legacy monolith to Docker
     and Proxmox").
   - Qualified freelancers submit formal bids detailing their approach, rate,
     and milestone breakdown.
   - The buyer shortlists candidates, conducts real-time interviews, and issues a
     binding contract offer.

Talent Search and Categorization
--------------------------------

The discovery engine enables buyers to pinpoint specialists across deep skill
taxonomies:

- **Faceted Search Filters**: Category (*Web Development*, *Mobile Apps*,
  *Graphic Design*, *Data Entry*), hourly rate ranges, country / timezone, English
  proficiency, and freelancer tier (*Top Rated*, *Rising Talent*).
- **Profile Credentials**: Verified identity (KYC badge), past contract
  earnings, client testimonial history, portfolio case studies, and verified
  coding assessments.
- **Job-to-Talent Matching**: Analyzes job brief keywords against freelancer skill
  vectors to invite qualified candidates automatically when a new job is posted.

Milestone Escrow Lifecycle
--------------------------

Trust in a freelance marketplace requires that clients do not risk losing money
on unrendered services and freelancers do not risk working without guaranteed
payment. The **Milestone Escrow Engine** enforces this balance:

.. list-table:: Milestone Escrow State Machine
   :header-rows: 1
   :widths: 16 16 34 34

   * - Source State
     - Target State
     - Trigger / Event
     - System Invariants & Actions
   * - ``DRAFT``
     - ``FUNDED``
     - Client accepts contract and pays milestone.
     - Funds debited from client payment method into platform escrow ledger.
   * - ``FUNDED``
     - ``IN_PROGRESS``
     - Freelancer starts work on milestone.
     - Active contract timer begins; deliverables expected before deadline.
   * - ``IN_PROGRESS``
     - ``UNDER_REVIEW``
     - Freelancer uploads deliverables for review.
     - Automatic 14-day client review timer starts; files locked for inspection.
   * - ``UNDER_REVIEW``
     - ``REVISION``
     - Client requests adjustments within scope.
     - Revision count decremented; returned to freelancer with feedback notes.
   * - ``UNDER_REVIEW``
     - ``RELEASED``
     - Client approves work or 14-day auto-release.
     - Platform commission deducted (10–20%); net funds credited to seller wallet.
   * - ``UNDER_REVIEW``
     - ``DISPUTED``
     - Disagreement over deliverables or terms.
     - Funds remain frozen in escrow; assigned to platform mediator for review.

Double-Blind Reputation and Job Success Score
---------------------------------------------

Traditional public review systems suffer from **retaliatory bias**: clients or
freelancers fear leaving honest criticism because the other party might retaliate
with a negative rating.

To eliminate this vulnerability, the platform implements a **Double-Blind Review
System**:

1. Upon contract completion, both the client and the freelancer are invited to
   submit feedback within 14 days.
2. The review consists of:

   - **Public Feedback**: 1-to-5 star rating across categories (Quality,
     Communication, Deadline Adherence) plus written comments.
   - **Private Feedback**: Confidential assessment (e.g., "How likely are you to
     work with this party again?").

3. **Simultaneous Reveal**: Neither party's review is published or visible to the
   other until **both parties have submitted**, or until the 14-day review window
   permanently expires.
4. **Job Success Score (JSS)**: A rolling weighted score calculated over 6-month,
   12-month, and 24-month windows, factoring in contract completion rates, long-term
   client relationships, and private satisfaction scores.

Commission, Ledger, and Payout Architecture
-------------------------------------------

The financial architecture requires double-entry accounting to maintain platform
solvency:

- **Platform Commission (Take-Rate)**: A sliding-scale service fee (e.g., 20% on the
  first $500 earned with a client, 10% on billings between $500 and $10,000, and 5%
  thereafter) is automatically deducted upon escrow release.
- **Security Clearance Window**: Released funds enter a *Pending Clearance* state
  for 5 business days to guard against fraudulent chargebacks or dispute filings
  before moving to *Available for Withdrawal*.
- **Payout Channels**: Integration with Stripe Connect (Express/Custom accounts),
  PayPal Payouts, Payoneer, or direct international wire transfer.
- **Tax Compliance**: Enforce digital filing of US W-8BEN (foreign contractors) or
  W-9 (US citizens) before unlocking payout capabilities.

Domain Data Model
-----------------

Below is a relational schema representing the freelance marketplace entities:

.. code-block:: sql

   -- User Accounts
   CREATE TABLE users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       email VARCHAR(120) UNIQUE NOT NULL,
       full_name VARCHAR(100) NOT NULL,
       user_type VARCHAR(20) NOT NULL, -- 'CLIENT', 'FREELANCER', 'ADMIN'
       country_code VARCHAR(2) NOT NULL,
       is_verified BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Freelancer Professional Profile
   CREATE TABLE freelancer_profiles (
       user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
       professional_title VARCHAR(120) NOT NULL,
       hourly_rate NUMERIC(10, 2) NOT NULL,
       bio TEXT NOT NULL,
       job_success_score NUMERIC(5, 2) DEFAULT 100.0,
       total_earnings NUMERIC(12, 2) DEFAULT 0.00,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Packaged Service Gigs
   CREATE TABLE gigs (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       freelancer_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       title VARCHAR(180) NOT NULL,
       category VARCHAR(60) NOT NULL,
       is_active BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Three-tier Gig Pricing Packages
   CREATE TABLE gig_packages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       gig_id UUID NOT NULL REFERENCES gigs(id) ON DELETE CASCADE,
       tier_name VARCHAR(20) NOT NULL, -- 'BASIC', 'STANDARD', 'PREMIUM'
       description TEXT NOT NULL,
       price NUMERIC(10, 2) NOT NULL,
       delivery_days INT NOT NULL,
       revisions_included INT NOT NULL,
       UNIQUE (gig_id, tier_name)
   );

   -- Client Job Posts (RFPs)
   CREATE TABLE job_posts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
       title VARCHAR(180) NOT NULL,
       category VARCHAR(60) NOT NULL,
       description TEXT NOT NULL,
       budget_type VARCHAR(20) NOT NULL, -- 'FIXED_PRICE', 'HOURLY'
       estimated_budget NUMERIC(10, 2),
       status VARCHAR(20) NOT NULL DEFAULT 'OPEN', -- 'OPEN', 'IN_CONTRACT', 'CLOSED'
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Freelancer Proposals / Bids
   CREATE TABLE proposals (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       job_post_id UUID NOT NULL REFERENCES job_posts(id) ON DELETE CASCADE,
       freelancer_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       cover_letter TEXT NOT NULL,
       bid_amount NUMERIC(10, 2) NOT NULL,
       delivery_days INT NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'SUBMITTED', -- 'SUBMITTED', 'SHORTLISTED', 'ACCEPTED', 'REJECTED'
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Active Contracts & Milestones
   CREATE TABLE contracts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       client_id UUID NOT NULL REFERENCES users(id),
       freelancer_id UUID NOT NULL REFERENCES users(id),
       job_post_id UUID REFERENCES job_posts(id),
       gig_id UUID REFERENCES gigs(id),
       title VARCHAR(180) NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE', -- 'ACTIVE', 'COMPLETED', 'DISPUTED'
       total_amount NUMERIC(10, 2) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   CREATE TABLE escrow_milestones (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       contract_id UUID NOT NULL REFERENCES contracts(id) ON DELETE CASCADE,
       title VARCHAR(120) NOT NULL,
       amount NUMERIC(10, 2) NOT NULL,
       status VARCHAR(25) NOT NULL DEFAULT 'PENDING_FUNDING', -- 'FUNDED', 'IN_PROGRESS', 'UNDER_REVIEW', 'RELEASED'
       due_date DATE,
       funded_at TIMESTAMPTZ,
       released_at TIMESTAMPTZ
   );

   -- Double-Blind Reviews
   CREATE TABLE reviews (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       contract_id UUID NOT NULL REFERENCES contracts(id),
       reviewer_id UUID NOT NULL REFERENCES users(id),
       recipient_id UUID NOT NULL REFERENCES users(id),
       public_rating INT NOT NULL CHECK (public_rating BETWEEN 1 AND 5),
       public_feedback TEXT NOT NULL,
       private_feedback_score INT,
       is_revealed BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
       UNIQUE (contract_id, reviewer_id)
   );

REST API Design
---------------

Core endpoints for managing gigs, proposals, escrow, and contracts:

.. list-table:: Primary API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Pattern
     - Action & Validation
   * - ``GET``
     - ``/api/v1/gigs``
     - Search and filter packaged service gigs by category and price.
   * - ``POST``
     - ``/api/v1/jobs``
     - Publish a client RFP with scope, budget, and required skills.
   * - ``POST``
     - ``/api/v1/jobs/{id}/proposals``
     - Submit freelancer bid with cover letter, milestones, and rate.
   * - ``POST``
     - ``/api/v1/contracts/hire``
     - Accept proposal or gig, create contract, and initialize escrow.
   * - ``POST``
     - ``/api/v1/milestones/{id}/fund``
     - Deposit milestone payment into platform escrow holding account.
   * - ``POST``
     - ``/api/v1/milestones/{id}/submit``
     - Upload deliverable files; starts 14-day client review timer.
   * - ``POST``
     - ``/api/v1/milestones/{id}/release``
     - Client approves work; releases funds to freelancer minus platform fee.
   * - ``POST``
     - ``/api/v1/contracts/{id}/reviews``
     - Submit double-blind review; reveals only when both parties submit.

Implementation Stages
---------------------

To manage the extensive scope of a multi-sided marketplace, implement the
platform in three progressive vertical slices:

Stage 1: Packaged Gigs and Direct Checkout (Fiverr Model)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. User registration with distinct client and freelancer profiles.
2. Gig catalog creation with three pricing tiers (Basic, Standard, Premium).
3. Direct gig purchase with payment capture into a single-milestone escrow.
4. Deliverable upload, client approval, and basic single-sided review.

Stage 2: Custom RFPs and Proposal Bidding (Upwork Model)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Client job posting form with skill tags and budget ranges.
2. Freelancer proposal bidding with custom rates, cover letters, and milestone breakdown.
3. Client contract creation, formal offer issuing, and multi-milestone escrow funding.
4. Revision request cycles and deliverable re-submission workflows.

Stage 3: Enterprise Trust, Double-Blind Reviews, and Payouts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Double-blind review submission and simultaneous reveal engine.
2. Rolling Job Success Score (JSS) calculation pipeline.
3. Automated platform take-rate deduction and double-entry wallet ledger.
4. Withdrawal processing via Stripe Connect / PayPal and dispute mediation console.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing and verifying a freelance marketplace implementation, test the
following critical operational scenarios:

1. **Escrow Double-Release Prevention**:
   Ensure milestone release and refund requests execute within an atomic
   database transaction with row-level locks (``SELECT ... FOR UPDATE``) to
   prevent race conditions where funds are released and simultaneously refunded.
2. **Review Leakage in API Responses**:
   Verify that ``GET /api/v1/contracts/{id}/reviews`` strictly sanitizes its
   response payload so that if Party A has submitted their review but Party B
   has not, Party A's rating and feedback cannot be inspected by Party B via
   network inspection or API probing.
3. **Automated 14-Day Milestone Release**:
   Test the background worker that scans for deliverables submitted over 14
   days ago without client action, verifying that escrow funds are safely and
   automatically transferred to the freelancer.
4. **Circumvention and Contact Detail Masking**:
   Verify that public job proposals and pre-hire chat messages are scanned for
   phone numbers, external emails, or Telegram handles to protect users from
   off-platform escrow scams.

Related Topics
--------------

- :doc:`full_stack_projects`: Additional practice projects categorized by difficulty.
- :doc:`live_support_chat_system`: Live customer support chat, agent presence, and ticketing.
- :doc:`garage_management_system`: Full-stack automotive workshop management with job cards and parts inventory.
- :doc:`../system_analysis_and_design/system_design`: Distributed architecture, service boundaries, and consistency patterns.
- :doc:`../backend/rest_api_design_patterns`: API versioning, idempotency keys, and structured error responses.
- :doc:`../software_testing/user_acceptance_testing`: Acceptance testing frameworks and multi-role scenario designs.
