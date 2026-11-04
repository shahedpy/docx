.. _digital-wallet-payment-platform:

Digital Wallet and P2P Money Transfer Platform (PayPal Concept)
===============================================================

.. figure:: assets/digital-wallet-payment-platform-architecture.svg
   :alt: Architectural diagram of a digital wallet and P2P money transfer platform illustrating double-entry accounting ledgers, idempotency protocols, multi-currency wallets, and anti-money laundering risk engines.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise digital wallet platform coordinates double-entry financial ledgers, strict API idempotency keys, multi-currency FX conversions, PCI-DSS tokenized card vaults, and real-time AML fraud scoring.

Overview
--------

A Digital Wallet and Peer-to-Peer (P2P) Money Transfer Platform coordinates instant personal
and commercial payments across borders (exemplified by platforms like PayPal, Venmo, Wise,
and Revolut). Unlike generic e-commerce applications where money movement is delegated entirely
to a third-party checkout gateway, a digital wallet platform functions as an actual financial
intermediary—holding user funds, executing domestic and international transfers in real time,
converting foreign currencies, and interfacing with traditional banking payment rails.

Engineering a high-scale financial platform demands uncompromising reliability:

- **Immutable Double-Entry Accounting**: Money can never be modeled as a simple mutable integer
  column (e.g. ``UPDATE accounts SET balance = balance + 50``). Every currency unit transferred
  must be represented as balanced debit and credit journal lines satisfying:

  .. math::

     \sum \text{Debits} = \sum \text{Credits}

- **Zero-Tolerance Idempotency Protocols**: Network packet drops, cellular timeouts, and user
  double-clicks must never result in duplicate financial debits. All transactional mutations
  require unique client-generated ``Idempotency-Key`` headers backed by SHA-256 payload verification.
- **P2P Send & Request Workflows**: Direct instant balance transfers using human-friendly
  identifiers (email address, phone number, handle, or QR code) alongside payment request
  escrow links for bill splitting and commercial invoices.
- **Multi-Currency Ledgers and FX Engine**: Supporting partitioned multi-currency wallet balances
  (USD, EUR, GBP, INR, JPY) with real-time mid-market exchange rates, spread margin buffers,
  and automated daily forex rebalancing.
- **Funding Rails and Tokenized Card Vaults**: Seamlessly linking credit/debit cards via
  PCI-DSS-compliant token vaults and bank accounts via automated clearing house (ACH / SEPA / FedNow)
  protocols with micro-deposit verification.
- **Fraud Detection, AML, and Tiered KYC Compliance**: Enforcing statutory Anti-Money Laundering
  (AML) regulations, Politically Exposed Persons (PEP) checks, OFAC sanctions screening, and
  progressive Know Your Customer (KYC) identity verification tiers.

This blueprint guides software engineers in building a resilient, auditable fintech core
that guarantees strict ACID transactional semantics under extreme concurrent load.

Core System Architecture
------------------------

A production digital wallet platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Identity & KYC Sentry**
     - Verify user credentials, authenticate via OAuth2/mTLS, enforce tiered KYC limits,
       and store encrypted identity documents.
     - ``User``, ``KycProfile``, ``IdentityDocument``, ``VerificationTier``, ``SanctionsLog``
   * - **P2P Transfer & Request**
     - Resolve recipient identifiers (email, phone, handle), coordinate instant P2P transfers,
       manage payment request escrow links, and split bills.
     - ``TransferOrder``, ``PaymentRequest``, ``EscrowHold``, ``RecipientIdentifier``
   * - **Double-Entry Ledger Core**
     - Maintain immutable chart of accounts, process balanced debit/credit journal entries,
       and guarantee zero-sum mathematical invariants.
     - ``LedgerAccount``, ``JournalEntry``, ``JournalLine``, ``BalanceSnapshot``
   * - **Multi-Currency FX Engine**
     - Ingest real-time forex rate feeds, compute dynamic exchange spreads, and manage
       multi-currency wallet balances per user.
     - ``CurrencyWallet``, ``ExchangeRate``, ``ForexSpreadRule``, ``CurrencyConversion``
   * - **Funding Rails & Card Vault**
     - Tokenize credit/debit cards under zero-PAN PCI-DSS storage policies, interface with
       ACH/SEPA/FedNow bank networks, and process payouts.
     - ``LinkedCardToken``, ``BankAccount``, ``BankDepositBatch``, ``PayoutDisbursement``
   * - **AML & Fraud Risk Sentry**
     - Monitor transaction velocity rules, evaluate device fingerprints, flag geolocation
       anomalies, and generate Suspicious Activity Reports (SAR).
     - ``FraudRule``, ``VelocityCounter``, ``RiskScore``, ``SuspiciousActivityReport``

Immutable Double-Entry Ledger and Account Balances
--------------------------------------------------

In a financial system, a user's wallet balance is not a single mutable column—it is the
mathematically verified derivative of all historical immutable journal lines:

.. list-table:: Double-Entry Ledger Account Classification
   :header-rows: 1
   :widths: 20 40 40

   * - Account Type
     - Financial Representation
     - Balance Equation Normal State
   * - **Assets**
     - Funds held in external commercial bank settlement accounts (e.g., Chase Operating Cash).
     - Debits increase balance (+), Credits decrease balance (-).
   * - **Liabilities**
     - Customer wallet balances owed to users (e.g., Alice's USD Wallet, Bob's EUR Wallet).
     - Credits increase balance (+), Debits decrease balance (-).
   * - **Revenues**
     - Transaction fees, FX spread markups, and instant withdrawal charges.
     - Credits increase balance (+), Debits decrease balance (-).
   * - **Expenses**
     - Interchange fees paid to card networks, bank wire costs, and promotional bonuses.
     - Debits increase balance (+), Credits decrease balance (-).

The P2P Money Transfer Journal Sequence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When Alice sends $100.00 from her wallet to Bob:

.. code-block:: text

   Alice ($100 Wallet) ───────────────> Bob ($100 Wallet)
            │                                    │
   Debit: Alice Liability Account       Credit: Bob Liability Account
          (Decreases Alice Balance)             (Increases Bob Balance)

Both sides of the transfer execute within a single atomic database transaction:

.. code-block:: sql

   BEGIN;

   -- 1. Create the parent Journal Entry
   INSERT INTO journal_entries (entry_number, reference_type, reference_id, description)
   VALUES (:entry_num, 'P2P_TRANSFER', :transfer_id, 'P2P Transfer from Alice to Bob')
   RETURNING id INTO :entry_id;

   -- 2. Line 1: Debit Alice's Liability Account (Decreases what the platform owes Alice)
   INSERT INTO journal_lines (entry_id, account_id, debit_amount, credit_amount)
   VALUES (:entry_id, :alice_account_id, 100.00, 0.00);

   -- 3. Line 2: Credit Bob's Liability Account (Increases what the platform owes Bob)
   INSERT INTO journal_lines (entry_id, account_id, debit_amount, credit_amount)
   VALUES (:entry_id, :bob_account_id, 0.00, 100.00);

   -- 4. Verify Zero-Sum Invariant
   -- SUM(debit) MUST equal SUM(credit) exactly: $100.00 = $100.00
   COMMIT;

Idempotency Protocol and Request Deduplication
----------------------------------------------

When a mobile client sends money over an unstable wireless connection, a network timeout may occur
after the server processes the payment but before the client receives the 200 OK acknowledgment.
The client automatically retries the request. Without idempotency guards, the recipient is paid twice:

.. code-block:: text

   Client ──[ POST /api/v1/transfers (Idempotency-Key: X) ]──> Gateway (Acquires Redis Lock)
                                                                       │
   Client <──[ 200 OK Receipt (Cached JSON Payload) ]─────────── Response

1. **Client Generates Key**: The client generates a unique UUID (e.g. ``c9b2f671-...``) and passes it in
   the ``Idempotency-Key`` HTTP header along with the request body.
2. **Gateway Lock Acquisition**: The API gateway hashes the request body (SHA-256) and attempts to acquire
   a Redis lock:

   .. code-block:: text

      SET lock:idempotency:{key} {sha256_hash} NX EX 86400

3. **In-Flight Deduplication**:

   - If the key is new: The request proceeds to the business engine, executes atomically, and caches
     the HTTP response status code and JSON receipt in Redis with a 24-hour TTL.
   - If the key exists and matches the payload hash: The gateway immediately short-circuits and
     returns the cached HTTP response without touching the database ledger.
   - If the key exists with a different payload hash: The gateway rejects the request with
     ``422 Unprocessable Entity`` (Idempotency Key Conflict).

Multi-Currency Wallets and FX Spread Margins
--------------------------------------------

International transfers convert funds between partitioned multi-currency wallets:

.. math::

   \text{Target Amount} = \text{Source Amount} \times \text{Mid-Market Rate} \times (1 - \text{Spread Margin})

Where:

- **Mid-Market Rate**: The real-time wholesale interbank exchange rate (e.g., 1 USD = 0.92 EUR).
- **Spread Margin**: The platform's FX fee (e.g., 0.5% to 1.5%), guaranteeing revenue on currency conversions.
- **Fee Journaling**: The spread margin is credited directly to the platform's FX Revenue ledger account
  during the conversion transaction.

Tiered KYC Verification and AML Risk Sentry
-------------------------------------------

To comply with global regulatory frameworks (FinCEN, FCA, BaFin), the platform enforces progressive
Know Your Customer (KYC) identity verification tiers:

.. list-table:: Progressive KYC Verification Tiers
   :header-rows: 1
   :widths: 15 25 30 30

   * - Tier Level
     - Required Credentials
     - Transaction Limits
     - Regulatory Oversight
   * - **Tier 1 (Basic)**
     - Verified email address and mobile phone SMS OTP.
     - Max $500 per transaction; $1,000 monthly volume.
     - P2P transfers allowed; bank withdrawal disabled.
   * - **Tier 2 (Standard)**
     - Government photo ID (Passport, Driver's License) + selfie liveness check.
     - Max $10,000 per transaction; $25,000 monthly volume.
     - Full P2P, bank linking, and debit card payouts enabled.
   * - **Tier 3 (Merchant)**
     - Business registration, proof of physical address, Tax ID (EIN/VAT), UBO disclosure.
     - Unlimited transaction volume; subject to custom merchant contracts.
     - Full merchant checkout SDK access and multi-currency payouts.

- **Real-Time Velocity Checks**: The risk sentry tracks rolling transaction counts in Redis
  (e.g., max 5 transfers per hour, max $5,000 per 24 hours). Velocity surges trigger automated
  step-up authentication (2FA SMS/TOTP) or temporary compliance hold.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the digital wallet domain:

.. code-block:: sql

   -- User Identities and Verification
   CREATE TABLE users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       email VARCHAR(255) NOT NULL UNIQUE,
       phone_number VARCHAR(40) NOT NULL UNIQUE,
       username VARCHAR(50) NOT NULL UNIQUE,
       full_name VARCHAR(120) NOT NULL,
       kyc_tier INT NOT NULL DEFAULT 1 CHECK (kyc_tier BETWEEN 1 AND 3),
       is_suspended BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_users_identifiers ON users(email, phone_number, username);

   -- Multi-Currency User Wallets
   CREATE TABLE wallets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
       currency VARCHAR(3) NOT NULL DEFAULT 'USD', -- USD, EUR, GBP, JPY, CAD
       is_primary BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_user_currency UNIQUE (user_id, currency)
   );

   -- Double-Entry Chart of Accounts
   CREATE TABLE ledger_accounts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       wallet_id UUID UNIQUE REFERENCES wallets(id) ON DELETE RESTRICT,
       account_name VARCHAR(150) NOT NULL,
       account_type VARCHAR(20) NOT NULL CHECK (account_type IN ('ASSET', 'LIABILITY', 'EQUITY', 'REVENUE', 'EXPENSE')),
       currency VARCHAR(3) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Master Journal Entries
   CREATE TABLE journal_entries (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       entry_number VARCHAR(50) NOT NULL UNIQUE,
       reference_type VARCHAR(30) NOT NULL, -- P2P_TRANSFER, CARD_DEPOSIT, BANK_WITHDRAWAL, FX_CONVERSION
       reference_id UUID,
       description TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Balanced Debit and Credit Lines
   CREATE TABLE journal_lines (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       entry_id UUID NOT NULL REFERENCES journal_entries(id) ON DELETE CASCADE,
       account_id UUID NOT NULL REFERENCES ledger_accounts(id) ON DELETE RESTRICT,
       debit_amount NUMERIC(14, 4) NOT NULL DEFAULT 0.0000,
       credit_amount NUMERIC(14, 4) NOT NULL DEFAULT 0.0000,
       CHECK (debit_amount >= 0 AND credit_amount >= 0),
       CHECK (debit_amount > 0 OR credit_amount > 0)
   );

   CREATE INDEX idx_journal_lines_account ON journal_lines(account_id, entry_id);

   -- P2P Transfer Orders
   CREATE TABLE transfers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       idempotency_key VARCHAR(64) NOT NULL UNIQUE,
       sender_user_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
       recipient_user_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
       source_currency VARCHAR(3) NOT NULL,
       target_currency VARCHAR(3) NOT NULL,
       source_amount NUMERIC(12, 2) NOT NULL CHECK (source_amount > 0),
       target_amount NUMERIC(12, 2) NOT NULL CHECK (target_amount > 0),
       fx_exchange_rate NUMERIC(10, 6) NOT NULL DEFAULT 1.000000,
       fee_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       note VARCHAR(255),
       status VARCHAR(20) NOT NULL DEFAULT 'COMPLETED' CHECK (status IN ('PENDING', 'COMPLETED', 'FAILED', 'CANCELLED')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Payment Request Links (Request Money / Split Bills)
   CREATE TABLE payment_requests (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       requester_user_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
       payer_identifier VARCHAR(255), -- email or phone (optional for public links)
       amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       note VARCHAR(255),
       status VARCHAR(20) NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'PAID', 'DECLINED', 'EXPIRED')),
       expires_at TIMESTAMPTZ NOT NULL DEFAULT (CURRENT_TIMESTAMP + INTERVAL '14 days'),
       shareable_token VARCHAR(64) NOT NULL UNIQUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Tokenized Funding Instruments (PCI-DSS Scoped)
   CREATE TABLE linked_funding_instruments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       instrument_type VARCHAR(20) NOT NULL CHECK (instrument_type IN ('DEBIT_CARD', 'CREDIT_CARD', 'BANK_ACCOUNT')),
       provider_token VARCHAR(255) NOT NULL, -- Stripe / Plaid token (No raw PAN)
       masked_account_number VARCHAR(10) NOT NULL, -- e.g. "•••• 4242"
       bank_or_issuer_name VARCHAR(100),
       is_verified BOOLEAN NOT NULL DEFAULT FALSE,
       is_default BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A production digital wallet backend exposes the following primary endpoints:

.. list-table:: Primary Digital Wallet REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/wallets/balances``
     - Retrieve all multi-currency wallet balances for the authenticated user.
   * - ``POST``
     - ``/api/v1/transfers/send``
     - Execute P2P money transfer with mandatory ``Idempotency-Key`` header.
   * - ``POST``
     - ``/api/v1/payment-requests``
     - Create shareable payment request or split bill link with expiration date.
   * - ``GET``
     - ``/api/v1/payment-requests/{token}``
     - Public payer portal endpoint displaying invoice amount and checkout buttons.
   * - ``POST``
     - ``/api/v1/wallets/convert-currency``
     - Convert funds between user's multi-currency wallets at mid-market FX rates.
   * - ``POST``
     - ``/api/v1/funding/link-card``
     - Tokenize and link payment card via PCI-DSS token exchange.
   * - ``POST``
     - ``/api/v1/funding/withdraw``
     - Request disbursement to verified external bank account or debit card.
   * - ``GET``
     - ``/api/v1/transactions/ledger-history``
     - Query chronological statement of debits, credits, and balance snapshots.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Multi-Currency Wallets, Double-Entry Ledger, and P2P Transfers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. User registration, passwordless SMS/email OTP authentication, and profile management.
2. Relational schema implementing double-entry `ledger_accounts`, `journal_entries`, and `lines`.
3. P2P money transfer engine supporting recipient lookup by email, phone, or username.
4. Idempotency middleware verifying `Idempotency-Key` headers and caching receipts in Redis.
5. In-memory balance calculation with row-level locking (`SELECT ... FOR UPDATE`).

Stage 2: Payment Requests, Multi-Currency FX, and Card Tokenization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Payment request generator creating tokenized public checkout URLs and QR codes.
2. Multi-currency wallet engine supporting USD, EUR, GBP with automated FX rate feeds.
3. Card tokenization integration (Stripe / Checkout.com SDK) under zero-PAN storage policies.
4. Digital wallet top-up flow transferring funds from linked cards to wallet liability accounts.
5. Transaction statement exporter compiling downloadable monthly PDF bank statements.

Stage 3: Bank Rails (ACH/SEPA), Tiered KYC, and AML Risk Sentry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. External bank account linking via Plaid / open banking token exchanges.
2. Automated clearing house (ACH / SEPA) batch deposit and withdrawal disbursement workers.
3. Multi-tier KYC verification flow with encrypted document storage in Amazon S3.
4. Real-time velocity rule engine in Redis tracking 1h, 24h, and 30d transaction limits.
5. Sanctions watchlist screening (OFAC) and automated Suspicious Activity Report (SAR) generation.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a digital wallet implementation, test these mission-critical financial behaviors:

1. **Deadlock-Free Concurrent Bidirectional Transfers**:
   Simulate User :math:`A` sending $100 to User :math:`B` at the exact same millisecond that User :math:`B`
   sends $50 to User :math:`A`. If both transactions lock account rows in un-ordered sequences,
   a database deadlock occurs. The transfer service must enforce consistent primary key ordering
   (e.g., always locking ``MIN(account_id)`` followed by ``MAX(account_id)``) to guarantee deadlock-free execution.
2. **Network Timeout Idempotency Replay**:
   Simulate an HTTP client sending a transfer request, intentionally severing the TCP connection
   after the database commits, and retrying the exact same request 3 seconds later with the same
   ``Idempotency-Key``. The system must return the cached 200 OK receipt without creating a second
   journal entry or double-debiting the sender.
3. **Non-Negative Balance Invariant Under High Concurrency**:
   Simulate a user with a $100 balance firing 10 concurrent requests of $100 each within 10 milliseconds.
   The database-level row lock (``SELECT balance FROM accounts WHERE id = :id FOR UPDATE``) must ensure
   that exactly one request succeeds while the remaining nine are rejected with ``400 Insufficient Funds``.
4. **Unclaimed Escrow Reversal After Expiration**:
   Verify that if a user sends money to an unregistered phone number or email, the funds are held
   in an escrow liability account. If the recipient does not register within 30 days, an automated
   BullMQ cron job releases the escrow hold and refunds the sender's wallet atomically.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`enterprise_resource_planning_system`: General ledger, chart of accounts, and double-entry accounting.
- :doc:`online_lottery_platform`: Cryptographic random seed vaults and prize escrow ledgers.
- :doc:`customer_relationship_management_system`: Invoicing, partial payments, and client billing.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, PCI-DSS compliance, and token vaults.
