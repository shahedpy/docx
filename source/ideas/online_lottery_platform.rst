.. _online-lottery-platform:

Online Lottery and Sweepstakes Platform
=======================================

.. figure:: assets/online-lottery-platform-architecture.svg
   :alt: Architectural diagram of an online lottery and sweepstakes platform illustrating ticket purchase concurrency, commit-reveal provable fairness, draw state machines, pari-mutuel prize allocation, and responsible gaming ledgers.
   :align: center
   :width: 100%
   :class: topic-infographic

   A high-integrity online lottery platform combines high-concurrency ticket purchasing, commit-reveal verifiable randomness, bitwise winner matching, and double-entry prize escrows.

Overview
--------

An Online Lottery and Sweepstakes Platform coordinates the end-to-end lifecycle of
digital numbers games (such as Lotto 6/49 or Powerball-style draws), fixed-supply raffle
draws, and jackpot countdowns. Unlike standard commercial e-commerce, lottery software
operates in a strictly regulated, high-trust environment where cryptographic integrity,
financial auditability, and verifiable fairness are mission-critical.

The central engineering challenge of an online lottery system is **trust**:

- How do players know the system administrator did not secretly generate the winning
  numbers to match an accomplice's ticket?
- How does the system prevent race conditions when thousands of users rush to buy
  specific sequential raffle numbers in the final minutes before a draw?
- How can the platform evaluate 500,000 purchased tickets against drawn winning numbers
  in sub-second time without blocking database threads?
- How are prize funds strictly segregated from operator revenues using double-entry
  accounting principles?

This blueprint guides full-stack engineers in designing a provably fair, high-concurrency
lottery platform utilizing cryptographic commit-reveal schemes, distributed inventory
locking, bitwise set-matching algorithms, and responsible gaming safeguards.

Core System Architecture
------------------------

A production online lottery platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Player Portal & Catalog**
     - Showcase active games (Lotto 6/49, fixed raffles), scheduled draw calendar countdowns,
       interactive lucky number pickers, and quick-pick CSPRNG generators.
     - ``LotteryGame``, ``LotteryDraw``, ``NumberSelection``, ``QuickPickGenerator``
   * - **Atomic Ticket Sales**
     - Acquire distributed locks on sequential raffle tickets, validate wallet balances,
       execute atomic purchases, and issue cryptographic ticket serial hashes.
     - ``LotteryTicket``, ``TicketSerialHash``, ``UserWallet``, ``DistributedLock``
   * - **Provably Fair Seed Vault**
     - Manage commit-reveal cryptographic lifecycles, publish pre-draw SHA-256 seed hashes,
       and ingest external unbiasable public entropy (e.g., drand beacon or Bitcoin block).
     - ``SeedCommitment``, ``PublicEntropyBeacon``, ``RevealedSeed``, ``DrawEntropy``
   * - **Draw Engine & Matcher**
     - Enforce strict draw state machine (Sales Open &rarr; Locked &rarr; Drawing &rarr; Settled),
       execute bitwise ticket matching, and provide independent public verification.
     - ``DrawState``, ``WinningNumbers``, ``BitwiseTicketMask``, ``VerificationAudit``
   * - **Pari-Mutuel Prize Pool**
     - Allocate prize tiers (e.g., Tier 1: 50%, Tier 2: 20%), accumulate unclaimed jackpot
       rollovers, divide pool shares among matching winners, and credit wallets.
     - ``PrizePool``, ``PrizeTier``, ``JackpotRollover``, ``WinnerClaim``
   * - **Ledger & Compliance**
     - Enforce double-entry accounting separating prize escrow from operator margins,
       administer responsible gaming limits (deposit caps, self-exclusion), and audit logs.
     - ``DoubleEntryLedger``, ``EscrowAccount``, ``ResponsibleGamingPolicy``, ``KycProfile``

Cryptographic Provable Fairness and Verifiable Randomness
---------------------------------------------------------

In traditional lotteries, physical air-mix machines drop mechanical balls on live television.
In a digital lottery, provable fairness is established mathematically using a
**Commit-Reveal Scheme** combined with external public entropy:

1. **Step 1: Seed Pre-Commitment (Before Sales Open)**:
   Before any player can purchase a ticket for a scheduled draw, the platform generates a
   cryptographically secure 256-bit random string called the ``ServerSeed``. The system
   calculates its SHA-256 hash:

   .. code-block:: text

      CommitmentHash = SHA-256(ServerSeed)

   This ``CommitmentHash`` is published immediately on the public draw page and anchored
   in an immutable transparency log. Because a cryptographic hash is a one-way function,
   players know the seed has been committed, yet neither players nor the operator can
   predict future numbers based solely on the hash.

2. **Step 2: Sales Lockdown**:
   At exactly $T_{\text{cutoff}}$ (e.g., 5 minutes prior to the draw), the system triggers
   an immutable state transition to ``SALES_LOCKED``. No additional tickets can be
   purchased, modified, or canceled.

3. **Step 3: Public Entropy Ingestion (After Sales Close)**:
   To prove the operator did not craft a ``ServerSeed`` tailored to favor a specific ticket,
   the draw incorporates a public external entropy source that did not exist when sales were
   open. Standard sources include:

   - The cryptographic signature of a designated round from the `drand <https://drand.love/>`__
     public randomness beacon; or
   - The block hash of a future mined Bitcoin block (e.g., the block mined immediately after
     the draw cutoff timestamp).

4. **Step 4: Deterministic Random Number Generation**:
   The winning numbers are generated deterministically by seeding a HMAC-SHA256 pseudo-random
   generator with both the pre-committed ``ServerSeed`` and the public ``ExternalEntropy``:

   .. code-block:: text

      FinalRandomSeed = HMAC-SHA256(ServerSeed, ExternalEntropy)

   A Fisher-Yates shuffle algorithm seeded with ``FinalRandomSeed`` extracts the 6 winning
   numbers from the pool of 49.

5. **Step 5: Post-Draw Public Verification**:
   Once the draw concludes, the system reveals the unhashed ``ServerSeed``. Any player can:

   - Verify that ``SHA-256(ServerSeed) == CommitmentHash`` (proving the operator did not alter
     the seed after sales started);
   - Re-run the HMAC function with the published external entropy;
   - Confirm that the resulting numbers match the official drawn winning balls down to the exact digit.

High-Concurrency Ticket Purchase and Inventory Locking
------------------------------------------------------

Ticket purchasing experiences intense concurrency spikes, especially during multi-million
dollar jackpot countdowns or limited-edition raffle drops:

- **Sequential Raffle Collision Prevention**: In a raffle with 10,000 sequentially numbered
  tickets (#00001 to #10000), multiple users may attempt to select lucky number #07777 at
  the same second. The platform utilizes **Redis Redlock distributed locking**:

  .. code-block:: text

     SET lock:raffle_102:ticket_7777 "user_uuid" NX EX 120

  The temporary lease reserves the ticket for 2 minutes while the user confirms checkout.
  If payment succeeds, the ticket is permanently inserted into PostgreSQL with a unique
  constraint (``CONSTRAINT uq_draw_ticket UNIQUE (draw_id, ticket_number)``). If payment
  fails or times out, the lease expires, releasing the number back to the public pool.
- **Atomic Wallet Deductions**: Ticket creation and player balance deductions execute within
  a single atomic database transaction. If the player's wallet balance is insufficient,
  the purchase transaction aborts immediately without persisting the ticket.

High-Speed Winner Evaluation & Bitwise Number Matching
------------------------------------------------------

Evaluating hundreds of thousands of purchased tickets against drawn winning numbers must
not cause database thread starvation:

- **Bitmask Representation of Lottery Numbers**: In a standard Lotto 6/49 game, numbers
  range from 1 to 49. A 64-bit integer bitmask can represent any ticket selection by setting
  the $k$-th bit to 1.

  For example, a ticket with numbers $\{3, 12, 19, 24, 38, 45\}$ produces an integer mask:

  .. code-block:: text

     ticket_mask = (1 << 3) | (1 << 12) | (1 << 19) | (1 << 24) | (1 << 38) | (1 << 45)

- **Sub-Second Winner Determination**: When the winning numbers are drawn, the engine
  constructs ``winning_mask``. Determining how many numbers a ticket matched requires only
  a single bitwise ``AND`` operation followed by a CPU-native population count instruction
  (``popcount``):

  .. code-block:: text

     matched_count = popcount(ticket_mask & winning_mask)

  If ``matched_count == 6``, the ticket wins Tier 1 (Jackpot). If ``matched_count == 5``,
  it wins Tier 2. Modern CPUs can evaluate over 50 million ticket comparisons per second
  using vectorized SIMD bitwise instructions, allowing an asynchronous Celery or Go worker
  to evaluate 500,000 tickets in under 50 milliseconds.

Pari-Mutuel Prize Allocation, Rollovers, and Financial Ledgers
--------------------------------------------------------------

Online lotteries commonly operate on a **pari-mutuel** prize distribution model:

- **Prize Pool Distribution**: Total ticket sales revenue for a draw is divided according
  to a regulated formula:

  - *House Operating Margin / Good Causes*: 15% (operator revenue and charity deductions).
  - *Prize Escrow Pool*: 85% of total sales distributed across prize tiers:
    - *Tier 1 (Match 6)*: 50% of prize pool + previous rollover jackpot;
    - *Tier 2 (Match 5)*: 20% of prize pool;
    - *Tier 3 (Match 4)*: 15% of prize pool;
    - *Tier 4 (Match 3)*: Fixed nominal payout ($5.00 per winner).

- **Rollover Accumulator**: If no ticket matches all 6 numbers for Tier 1, the Tier 1 prize
  amount is not retained as operator profit. Instead, it automatically rolls over into the
  next scheduled draw's jackpot pool, causing the jackpot to grow progressively until won.
- **Double-Entry Prize Escrow Accounting**: Ticket revenues allocated to prizes are
  transferred to a segregated, ring-fenced ``PrizeEscrowAccount``. Operating expenses
  cannot be paid from this escrow. When a winner is calculated, an automated ledger
  entry debits the prize escrow account and credits the user's withdrawable wallet.

Regulatory Compliance, Responsible Gaming, and KYC
--------------------------------------------------

Operating gaming software requires rigorous compliance with jurisdictional licensing
standards:

- **Responsible Gaming Limits**: Players can configure binding restrictions within their
  profile:

  - *Deposit Limits*: Daily, weekly, or monthly maximum deposit caps;
  - *Loss Limits*: Maximum net loss permitted over a rolling 7-day period;
  - *Self-Exclusion*: Ability to lock one's account for a cooldown period (from 24 hours to
    permanent exclusion). During self-exclusion, all login attempts and ticket purchases are
    strictly rejected by API middleware.
- **High-Tier Payout KYC Gating**: Minor prize winnings (e.g., under $500) are credited
  instantly to player digital wallets. Major jackpot wins trigger a mandatory compliance
  hold requiring verified Know Your Customer (KYC) identity documentation, tax withholding
  calculations, and manual approval by a compliance officer before withdrawal release.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the lottery platform:

.. code-block:: sql

   -- Lottery Games and Game Configurations
   CREATE TABLE lottery_games (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Mega Jackpot 6/49
       game_type VARCHAR(30) NOT NULL CHECK (game_type IN ('LOTTO_NUMBERS', 'RAFFLE_FIXED', 'INSTANT_SWEEP')),
       numbers_to_pick INT NOT NULL DEFAULT 6,
       pool_max_number INT NOT NULL DEFAULT 49,
       ticket_price NUMERIC(10, 2) NOT NULL DEFAULT 2.00,
       house_margin_percent NUMERIC(5, 2) NOT NULL DEFAULT 15.00,
       is_active BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Scheduled Draws and Provably Fair Seed Vault
   CREATE TABLE lottery_draws (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       game_id UUID NOT NULL REFERENCES lottery_games(id),
       draw_number BIGINT NOT NULL,
       scheduled_draw_time TIMESTAMPTZ NOT NULL,
       sales_cutoff_time TIMESTAMPTZ NOT NULL,
       draw_status VARCHAR(20) NOT NULL DEFAULT 'SALES_OPEN'
           CHECK (draw_status IN ('UPCOMING', 'SALES_OPEN', 'SALES_LOCKED', 'DRAWING', 'SETTLED', 'CANCELLED')),
       -- Provably Fair Commit-Reveal Fields
       server_seed_hash CHAR(64) NOT NULL, -- Publicly published SHA-256 commitment hash
       server_seed_revealed TEXT,          -- Revealed only AFTER draw completes
       public_entropy_value TEXT,          -- External beacon output or block hash
       winning_numbers INT[],              -- Array of drawn numbers: e.g. {7, 14, 21, 33, 42, 48}
       winning_mask BIGINT,                -- 64-bit integer mask for bitwise matching
       jackpot_carried_over NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       total_sales_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_game_draw UNIQUE (game_id, draw_number)
   );

   -- Digital Tickets and Numbers Selected
   CREATE TABLE lottery_tickets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       draw_id UUID NOT NULL REFERENCES lottery_draws(id),
       user_id UUID NOT NULL REFERENCES auth_users(id),
       ticket_serial_hash CHAR(64) NOT NULL UNIQUE,
       ticket_mask BIGINT NOT NULL,       -- Bitwise mask of selected numbers
       selected_numbers INT[] NOT NULL,    -- Array of chosen numbers {3, 12, 19, 24, 38, 45}
       is_quick_pick BOOLEAN NOT NULL DEFAULT FALSE,
       ticket_price NUMERIC(10, 2) NOT NULL,
       matched_count INT,                 -- Evaluated after draw completes
       prize_amount NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
       is_winner BOOLEAN NOT NULL DEFAULT FALSE,
       purchased_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Prize Distribution Tiers
   CREATE TABLE prize_tiers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       game_id UUID NOT NULL REFERENCES lottery_games(id),
       tier_level INT NOT NULL,           -- Tier 1 = Jackpot (Match 6), Tier 2 = Match 5
       required_matches INT NOT NULL,     -- 6, 5, 4, 3
       pool_percentage NUMERIC(5, 2) NOT NULL, -- e.g., 50.00 for 50%
       fixed_payout NUMERIC(10, 2),       -- Optional fixed dollar payout for lower tiers
       PRIMARY KEY (game_id, tier_level)
   );

   -- Double-Entry Financial Wallets and Ledgers
   CREATE TABLE user_wallets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       user_id UUID NOT NULL UNIQUE REFERENCES auth_users(id),
       available_balance NUMERIC(12, 2) NOT NULL DEFAULT 0.00 CHECK (available_balance >= 0.00),
       locked_escrow_balance NUMERIC(12, 2) NOT NULL DEFAULT 0.00 CHECK (locked_escrow_balance >= 0.00),
       updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE financial_ledger_entries (
       id BIGSERIAL PRIMARY KEY,
       user_id UUID REFERENCES auth_users(id),
       draw_id UUID REFERENCES lottery_draws(id),
       entry_type VARCHAR(30) NOT NULL CHECK (entry_type IN ('TICKET_DEBIT', 'PRIZE_CREDIT', 'HOUSE_RAKE', 'ROLLOVER_TRANSFER')),
       debit_account VARCHAR(50) NOT NULL,
       credit_account VARCHAR(50) NOT NULL,
       amount NUMERIC(12, 2) NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Responsible Gaming Limits and Self-Exclusion
   CREATE TABLE responsible_gaming_profiles (
       user_id UUID PRIMARY KEY REFERENCES auth_users(id),
       daily_deposit_limit NUMERIC(10, 2),
       weekly_deposit_limit NUMERIC(10, 2),
       is_self_excluded BOOLEAN NOT NULL DEFAULT FALSE,
       self_exclusion_until TIMESTAMPTZ,
       kyc_verified BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A lottery backend exposes the following primary endpoints:

.. list-table:: Primary Lottery REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/lottery/draws/active``
     - List active upcoming lottery draws, countdown clocks, and current jackpot amounts.
   * - ``GET``
     - ``/api/v1/lottery/draws/{id}/commitment``
     - Retrieve published pre-draw SHA-256 seed hash for provable fairness audit.
   * - ``POST``
     - ``/api/v1/lottery/tickets/purchase``
     - Execute atomic ticket purchase with distributed lock and wallet debit.
   * - ``GET``
     - ``/api/v1/lottery/draws/{id}/verify``
     - Public verification endpoint returning revealed seeds, external entropy, and math proofs.
   * - ``GET``
     - ``/api/v1/player/tickets``
     - Player's historical ticket docket with matched number counts and win status.
   * - ``POST``
     - ``/api/v1/player/limits``
     - Configure responsible gaming deposit ceilings or trigger self-exclusion.
   * - ``POST``
     - ``/api/v1/compliance/claims/{id}/payout``
     - Compliance officer approval for high-tier jackpot claims with tax withholding.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Player Ticket Purchase, Draw Calendar, and Wallet Deductions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Active lottery game catalog and scheduled countdown draw calendar.
2. Interactive lucky number picker with quick-pick CSPRNG number generator.
3. User digital wallet with deposit gateway and balance tracking.
4. Atomic ticket purchasing with distributed locks preventing double-ticket selling.
5. Historical ticket docket for players displaying active ticket selections.

Stage 2: Commit-Reveal Cryptographic Seed Engine and Winner Matching
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Cryptographic seed vault generating and publishing SHA-256 seed commitments before sales open.
2. Draw state machine enforcing absolute ticket sales cutoff prior to draw execution.
3. Ingestion of external unbiasable public entropy (drand beacon / Bitcoin block hash).
4. High-performance bitwise ticket matching engine calculating matching numbers.
5. Public verification web tool enabling players to independently verify draw fairness.

Stage 3: Pari-Mutuel Prize Allocation, Rollovers, and Compliance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Pari-mutuel prize pool calculator dividing funds among matching tier winners.
2. Unclaimed jackpot rollover engine transferring funds to subsequent scheduled draws.
3. Double-entry financial accounting ledger segregating prize escrow from house margin.
4. Responsible gaming controls (deposit limits, loss thresholds, and self-exclusion lockouts).
5. KYC compliance review queue for jackpot claims exceeding regulatory thresholds.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a lottery implementation, test these mission-critical operational behaviors:

1. **Atomic Sequential Ticket Concurrency Collision**:
   Simulate 100 concurrent workers attempting to purchase the exact same sequential raffle
   ticket (#04218) simultaneously. The system must utilize Redis Redlock or database row locks,
   allowing exactly one purchase to succeed while returning ``409 Conflict`` to the remaining 99.
2. **Sales Cutoff Injection Prevention**:
   Simulate an API request attempting to insert a ticket with a timestamp 1 millisecond after
   the ``sales_cutoff_time``. The API must reject the ticket with ``403 Forbidden``, proving
   that tickets cannot be purchased once the draw has entered its locked state.
3. **Commit-Reveal Seed Tamper Interception**:
   Test the public verification endpoint by modifying a single character of the revealed
   ``ServerSeed``. The validator must immediately flag the discrepancy, proving that the
   revealed seed does not match the pre-committed ``server_seed_hash``.
4. **Self-Exclusion Hard Gating**:
   Verify that a player who has triggered a 30-day self-exclusion cannot deposit funds,
   place ticket orders, or participate in syndicates through any API endpoint, returning
   ``403 Account Self-Excluded``.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`freelance_marketplace_portal`: Escrow management, financial contracts, and two-sided portals.
- :doc:`restaurant_pos_system`: High-throughput transactional POS registers and audit logs.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Cryptographic hashing, secret hygiene, and financial security.
- :doc:`../software_testing/api_testing/index`: Functional and concurrency test suites for financial APIs.
