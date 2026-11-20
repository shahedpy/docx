.. _email-and-sms-marketing-platform:

Email and SMS Marketing Automation Platform
===========================================

.. figure:: assets/email-and-sms-marketing-platform-architecture.svg
   :alt: Architectural diagram of an email and SMS marketing automation platform illustrating audience segmentation, visual template builders, asynchronous dispatch worker pools, open/click telemetry, and deliverability compliance.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise multi-channel messaging platform coordinates audience segmentation, responsive MJML email compilation, rate-limited dispatch queues, telemetry tracking, and deliverability compliance.

Overview
--------

An Email and SMS Marketing Automation Platform empowers organizations to orchestrate
targeted, multi-channel broadcast campaigns, recurring newsletters, and behavior-triggered
drip sequences. Combining email and SMS within a unified marketing engine enables
businesses to pair the visual storytelling and deep engagement of rich HTML emails with
the immediacy and 98% open rates of direct SMS text messages.

Designing an enterprise marketing delivery platform introduces substantial full-stack
and distributed systems challenges:

- **High-Throughput Asynchronous Dispatch**: Blasting 100,000+ emails and SMS messages
  without overwhelming application servers, exhausting database connection pools, or
  triggering upstream SMTP/carrier rate-limit rejections (HTTP 429 / SMTP 421).
- **Cross-Client Email Rendering Consistency**: Email clients (Gmail, Apple Mail, Outlook
  desktop, Yahoo) employ drastically different, often ancient HTML/CSS rendering engines.
  Modern platforms rely on responsive markup languages (such as MJML) to compile
  fault-tolerant, table-based HTML with inlined CSS styles.
- **SMS Encoding and Character Budgeting**: Managing GSM-7 (160 characters per SMS segment)
  versus Unicode UCS-2 (70 characters per segment) encoding boundaries, handling multi-part
  concatenation (UDH), and complying with regional telecommunications regulations (e.g.,
  10DLC in the US, sender ID whitelisting).
- **Telemetry and Deliverability Compliance**: Processing incoming webhook telemetry
  (Opens, Clicks, Delivery Receipts, Bounces, Spam Complaints) in real time while enforcing
  strict CAN-SPAM and GDPR requirements, including mandatory one-click unsubscribe headers
  and automated hard-bounce suppression lists.

This blueprint guides engineers in constructing a scalable, production-grade marketing
automation platform.

Core System Architecture
------------------------

A production marketing platform coordinates six primary functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Audience & Segmentation**
     - Maintain master contact profiles, custom attributes, static subscriber lists, and
       dynamic rule-based segments evaluating real-time behavioral criteria.
     - ``Contact``, ``ContactList``, ``DynamicSegment``, ``CustomField``, ``ContactTag``
   * - **Visual Template Builders**
     - Compile responsive MJML markup into cross-client HTML emails, interpolate dynamic
       merge tags (``{{first_name}}``), and compute SMS character segment limits.
     - ``EmailTemplate``, ``SmsTemplate``, ``MjmlCompiler``, ``MergeTagRegistry``
   * - **Campaign Orchestrator**
     - Schedule one-off broadcasts, configure multi-variant A/B split tests, and execute
       multi-step behavioral drip funnels with time delays.
     - ``Campaign``, ``DripSequence``, ``SequenceStep``, ``AbTestSplit``
   * - **Dispatch & Worker Pool**
     - Distribute outbound messages across worker queues (Celery/BullMQ), apply token-bucket
       rate limits per relay, and route traffic across multi-gateway failovers.
     - ``DispatchJob``, ``RateLimiter``, ``SmtpRelayPool``, ``SmsGatewayProvider``
   * - **Telemetry & Tracking**
     - Inject 1x1 transparent open-tracking pixels, rewrite hyperlinks for click-through
       rate (CTR) heatmaps, and ingest webhook delivery status reports (DLR).
     - ``TrackingPixel``, ``LinkRedirector``, ``MessageEvent``, ``DeliveryReceipt``
   * - **Deliverability & Credits**
     - Enforce RFC 8058 one-click unsubscribes, maintain global suppression lists for hard
       bounces, handle SMS opt-out keywords (``STOP``), and manage credit wallets.
     - ``SuppressionList``, ``UnsubscribeRequest``, ``CreditWallet``, ``SubscriptionPlan``

Audience Segmentation, Custom Attributes, and Merge Tags
--------------------------------------------------------

High-converting marketing depends on precise targeting rather than indiscriminate blasts:

- **Dynamic JSONB Custom Attributes**: Contacts store arbitrary demographic and purchase
  metadata (e.g., ``loyalty_tier``, ``last_purchase_date``, ``city``) in indexed JSONB
  columns, allowing marketers to define custom attributes without database schema migrations.
- **Dynamic Behavioral Segments**: Segments represent live database filters rather than
  static lists. For example, a segment named *Active Engaged Customers* evaluates:

  .. code-block:: text

     opened_email_within_days <= 14
     AND custom_attributes->>'loyalty_tier' = 'GOLD'
     AND status = 'SUBSCRIBED'

  Whenever a campaign targets this segment, the query resolves the exact matching audience
  at the moment of dispatch.
- **Bulk CSV Importer and Phone Normalization**: Contact ingestion pipelines validate
  email syntax, verify domain MX records, and normalize phone numbers into international
  E.164 format (e.g., ``+14155552671``) to prevent carrier routing failures.

Template Builders: MJML Email Compilation and SMS Encodings
-----------------------------------------------------------

Creating messages that render flawlessly across thousands of device types requires
specialized compilation:

- **MJML (Markup Language for Responsive Email)**: Raw HTML emails require nested
  tables, conditional Outlook XML comments (``<!--[if mso]>``), and extensive CSS inlining.
  The platform utilizes MJML as an intermediate representation:

  .. code-block:: xml

     <mjml>
       <mj-body>
         <mj-section>
           <mj-column>
             <mj-text font-size="20px" color="#1E293B">Hello {{first_name}},</mj-text>
             <mj-button href="{{claim_url}}">Claim Your Offer</mj-button>
           </mj-column>
         </mj-section>
       </mj-body>
     </mjml>

  The backend compiles this semantic markup into cross-client HTML, inlining CSS directly
  into tag attributes.
- **SMS Encoding and Character Budgeting**:

  - *GSM-7 Encoding*: Standard alphanumeric Latin characters. Each SMS segment accommodates
    up to 160 characters. If a message exceeds 160 characters, it concatenates into
    multi-part messages of 153 characters each (7 characters reserved for the User Data
    Header / UDH).
  - *UCS-2 (Unicode) Encoding*: Triggered if the message contains emojis (e.g., :sparkles:)
    or non-Latin characters (Arabic, Cyrillic, Chinese). Segment capacity immediately drops
    from 160 to 70 characters (or 67 characters in multi-part messages).
  - The template builder alerts the user in real time when a single emoji triples their
    campaign's SMS credit consumption.

Campaign Dispatch Engine, Rate Limiting, and Worker Queues
----------------------------------------------------------

Sending high volumes requires strict flow control to protect sender domain reputation:

- **Asynchronous Chunking**: When an email campaign targeting 50,000 contacts is fired,
  the orchestrator breaks the audience into batches of 500 contacts, enqueueing background
  jobs in Redis (via Celery, BullMQ, or Sidekiq).
- **Leaky Bucket Rate Limiting**: Sending too many messages per second triggers ISP throttling
  (e.g., Gmail or Yahoo returning temporary deferral codes). The dispatch queue applies a
  leaky bucket rate limiter enforcing pre-configured thresholds per SMTP relay
  (e.g., maximum 50 messages/second on IP Pool A).
- **Timezone-Optimized Delivery**: Instead of blasting all recipients simultaneously,
  the scheduler can dispatch messages phased by the recipient's local time (e.g., delivering
  at 9:00 AM local time across global time zones).
- **Automated Drip Sequences**: Marketers define branching lifecycle journeys:

  .. code-block:: text

     Trigger: User Signs Up
       │
       ▼
     Send: Welcome Email (Immediate)
       │
       ▼
     Delay: Wait 3 Days
       │
       ├── If Opened ──> Send: Advanced Tips Email
       └── If Not Opened ──> Send: SMS Reminder ("Did you see our welcome guide?")

Telemetry: Tracking Pixels, Link Rewrites, and DLR Webhooks
-----------------------------------------------------------

Measuring campaign performance requires low-latency telemetry ingestion:

- **1x1 Transparent Tracking Pixel**: An invisible GIF image is appended to outbound
  HTML emails:

  .. code-block:: html

     <img src="https://track.mailguru.com/open/msg_uuid.gif" width="1" height="1" alt="" />

  When the recipient opens the email, their mail client requests the GIF. The tracking
  endpoint records an ``OPENED`` event containing the timestamp, client IP geolocation,
  and User-Agent header.
- **Link Rewriting and Click Heatmaps**: All hyperlinks in the email body are transformed
  during compilation:

  .. code-block:: text

     Original: https://brand.com/products/sale
     Rewritten: https://track.mailguru.com/click?token=eyJtc2dfaWQiOi...

  When clicked, the tracker logs the ``CLICKED`` event, increments the link's specific CTR
  counter, and immediately issues an HTTP 302 redirect to the destination URL.
- **Webhook Delivery Status Receipts (DLR)**: Upstream SMTP relays (SendGrid, Mailgun, AWS SES)
  and SMS aggregators (Twilio, MessageBird) dispatch asynchronous webhooks reporting
  delivery status: ``DELIVERED``, ``BOUNCED``, ``DROPPED``, or ``SPAM_COMPLAINT``.

Deliverability, Compliance, and Suppression Lists
-------------------------------------------------

Maintaining sender reputation requires strict adherence to international anti-spam standards:

- **RFC 8058 One-Click Unsubscribe**: Outbound emails include mandatory email headers:

  .. code-block:: text

     List-Unsubscribe: <https://mailguru.com/unsub/token>, <mailto:unsub@mailguru.com?subject=unsub>
     List-Unsubscribe-Post: List-Unsubscribe=One-Click

  Modern mail clients (Gmail, Apple Mail) render an un-missable "Unsubscribe" banner at the
  top of the message window, allowing users to opt out cleanly without marking the message
  as spam.
- **Global Suppression List**: When an email address returns a hard bounce (e.g., SMTP code
  550 *Mailbox does not exist*) or submits a spam complaint via an ISP Feedback Loop (FBL),
  the address is added to a global suppression table. The dispatch worker skips suppressed
  addresses automatically, even if they remain present in future marketing lists.
- **SMS Opt-Out Keywords**: Inbound SMS webhooks parse text for keywords such as ``STOP``,
  ``UNSUBSCRIBE``, or ``CANCEL``. The system marks the contact's phone status as
  ``OPTED_OUT`` and sends a mandatory single confirmation reply: *"You have been unsubscribed
  and will receive no further messages"*.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the marketing automation domain:

.. code-block:: sql

   -- Contacts and Custom Attribute Profiles
   CREATE TABLE contacts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       email VARCHAR(255) UNIQUE,
       phone_e164 VARCHAR(30) UNIQUE, -- International E.164 format: +14155552671
       first_name VARCHAR(100),
       last_name VARCHAR(100),
       is_email_subscribed BOOLEAN NOT NULL DEFAULT TRUE,
       is_sms_subscribed BOOLEAN NOT NULL DEFAULT TRUE,
       custom_attributes JSONB NOT NULL DEFAULT '{}'::jsonb,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_contacts_attributes ON contacts USING gin (custom_attributes);

   -- Static Lists and Memberships
   CREATE TABLE contact_lists (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL UNIQUE,
       description TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE list_memberships (
       contact_id UUID NOT NULL REFERENCES contacts(id) ON DELETE CASCADE,
       list_id UUID NOT NULL REFERENCES contact_lists(id) ON DELETE CASCADE,
       subscribed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       PRIMARY KEY (contact_id, list_id)
   );

   -- Responsive Email and SMS Templates
   CREATE TABLE email_templates (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL,
       subject_line VARCHAR(255) NOT NULL,
       preview_text VARCHAR(255),
       mjml_source TEXT NOT NULL,
       compiled_html TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE sms_templates (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL,
       body_text TEXT NOT NULL,
       character_encoding VARCHAR(10) NOT NULL DEFAULT 'GSM7' CHECK (character_encoding IN ('GSM7', 'UCS2')),
       segment_count INT NOT NULL DEFAULT 1,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Marketing Campaigns and Broadcasts
   CREATE TABLE campaigns (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(150) NOT NULL,
       channel VARCHAR(20) NOT NULL CHECK (channel IN ('EMAIL', 'SMS')),
       status VARCHAR(20) NOT NULL DEFAULT 'DRAFT'
           CHECK (status IN ('DRAFT', 'SCHEDULED', 'DISPATCHING', 'SENT', 'PAUSED', 'CANCELLED')),
       email_template_id UUID REFERENCES email_templates(id),
       sms_template_id UUID REFERENCES sms_templates(id),
       target_list_id UUID REFERENCES contact_lists(id),
       scheduled_for TIMESTAMPTZ,
       total_recipients INT NOT NULL DEFAULT 0,
       delivered_count INT NOT NULL DEFAULT 0,
       opened_count INT NOT NULL DEFAULT 0,
       clicked_count INT NOT NULL DEFAULT 0,
       bounced_count INT NOT NULL DEFAULT 0,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Individual Message Dispatch Records
   CREATE TABLE campaign_messages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       campaign_id UUID NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
       contact_id UUID NOT NULL REFERENCES contacts(id),
       channel VARCHAR(20) NOT NULL,
       delivery_status VARCHAR(20) NOT NULL DEFAULT 'QUEUED'
           CHECK (delivery_status IN ('QUEUED', 'SENT', 'DELIVERED', 'OPENED', 'CLICKED', 'BOUNCED', 'FAILED')),
       gateway_message_id VARCHAR(100),
       dispatched_at TIMESTAMPTZ,
       delivered_at TIMESTAMPTZ
   );

   -- Telemetry Events (Opens, Clicks, Bounces)
   CREATE TABLE message_events (
       id BIGSERIAL PRIMARY KEY,
       message_id UUID NOT NULL REFERENCES campaign_messages(id) ON DELETE CASCADE,
       event_type VARCHAR(30) NOT NULL CHECK (event_type IN ('DELIVERED', 'OPEN', 'CLICK', 'HARD_BOUNCE', 'SPAM_COMPLAINT')),
       ip_address INET,
       user_agent TEXT,
       target_url TEXT, -- Populated for click events
       occurred_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Global Hard Bounce and Unsubscribe Suppression List
   CREATE TABLE suppression_list (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       identifier VARCHAR(255) NOT NULL UNIQUE, -- Email address or E.164 phone number
       reason VARCHAR(30) NOT NULL CHECK (reason IN ('UNSUBSCRIBED', 'HARD_BOUNCE', 'SPAM_COMPLAINT', 'MANUAL_SUPPRESSION')),
       suppressed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A marketing platform backend exposes the following primary endpoints:

.. list-table:: Primary Marketing REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``POST``
     - ``/api/v1/contacts/bulk-import``
     - Bulk CSV upload with phone normalization and attribute validation.
   * - ``POST``
     - ``/api/v1/templates/email/compile-mjml``
     - Convert semantic MJML markup into responsive, CSS-inlined HTML.
   * - ``POST``
     - ``/api/v1/campaigns``
     - Author and schedule a new Email or SMS broadcast campaign.
   * - ``POST``
     - ``/api/v1/campaigns/{id}/fire``
     - Trigger asynchronous background queue dispatch for a campaign.
   * - ``GET``
     - ``/api/v1/campaigns/{id}/analytics``
     - Retrieve delivery rates, open rates, click heatmaps, and bounce counts.
   * - ``GET``
     - ``/track/open/{message_id}.gif``
     - Public 1x1 tracking pixel endpoint recording email opens.
   * - ``GET``
     - ``/track/click``
     - Redirect tracking endpoint recording CTR and forwarding to destination.
   * - ``POST``
     - ``/webhooks/delivery-status``
     - Secure webhook receiver processing upstream SendGrid, AWS SES, or Twilio DLRs.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Contact Roster, Visual Builders, and Basic Broadcasts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Master contact directory with custom attribute JSONB fields and static lists.
2. Responsive MJML email template builder and SMS character counter.
3. Campaign creation wizard with recipient preview and immediate fire triggers.
4. Single-worker background dispatch loop sending via SMTP relay or Twilio API.
5. Unsubscribe link integration updating contact subscription flags.

Stage 2: Asynchronous Worker Pool, Telemetry Tracking, and Webhooks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Redis-backed distributed task queue chunking large campaigns into 500-recipient batches.
2. Leaky bucket rate limiter enforcing per-second thresholds per gateway.
3. 1x1 open-tracking transparent GIF endpoint and link rewriting click tracker.
4. Real-time webhook listener processing DLR delivery receipts and bounce events.
5. Campaign analytics dashboard displaying delivery, open, and click percentage bars.

Stage 3: Dynamic Audience Segmentation, Drips, and Deliverability Shield
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Dynamic query builder evaluating behavioral triggers (opened within X days, clicked URL).
2. Multi-step automated drip sequence engine with conditional branching.
3. Global hard bounce and spam complaint suppression list preventing re-sends.
4. Automatic SMS opt-out keyword listener (``STOP`` / ``CANCEL``).
5. Credit wallet billing system deducting email and SMS usage quotas.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a marketing automation implementation, test these mission-critical operational behaviors:

1. **Suppression List Hard Interception**:
   Ensure that an address present in the ``suppression_list`` table is permanently
   skipped by the dispatch worker, even if a user manually adds the address to a new
   contact list. The worker must log a ``SUPPRESSED_SKIPPED`` event without firing an SMTP call.
2. **Duplicate Webhook DLR Idempotency**:
   Simulate receiving identical delivery status webhooks from SendGrid or Twilio twice
   within 500 milliseconds. The webhook ingestion engine must enforce idempotency using
   unique gateway message IDs, preventing duplicate counter increments in campaign statistics.
3. **Leaky Bucket Throttling Under Surge**:
   Simulate firing three campaigns targeting 50,000 users simultaneously. Verify that the
   rate limiter holds excess worker jobs in the Redis queue without exceeding the configured
   maximum delivery rate of the underlying relay (e.g., 50 msgs/second).
4. **SMS Segment Boundary Concatenation Check**:
   Test the SMS character counter by submitting a message with 160 GSM-7 characters versus
   a message with 160 characters containing a single emoji (e.g., :smile:). Verify that the
   engine automatically switches encoding to UCS-2 and calculates the correct multi-part
   segment count (3 segments), deducting 3 SMS credits accordingly.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`live_support_chat_system`: Customer service live chat desks, ticketing, and CSAT metrics.
- :doc:`chat_rooms_portal`: Real-time WebSocket messaging, presence, and moderation.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Cryptographic hashing, secret hygiene, and webhook verification.
- :doc:`../software_testing/api_testing/index`: Functional and concurrency test suites for marketing APIs.

