.. _live-support-chat-system:

Live Support Chat and Helpdesk System
=====================================

.. figure:: assets/live-support-chat-system-architecture.svg
   :alt: Architectural diagram of a live support chat and helpdesk system illustrating the embeddable chat widget, knowledge base deflection, real-time agent presence, ticket escalation, paid SLAs, and CSAT surveys.
   :align: center
   :width: 100%
   :class: topic-infographic

   A modern support platform bridges synchronous real-time chat with asynchronous ticket lifecycles and self-service deflection.

Overview
--------

A Live Support Chat and Helpdesk System unites synchronous real-time customer
messaging with asynchronous support ticketing. Modern software platforms rely on
this dual-channel approach: web visitors receive instant answers through
interactive chat or self-service knowledge base deflection, while complex or
unresolved technical issues seamlessly escalate into trackable support tickets
with Service Level Agreement (SLA) guarantees.

This project blueprint guides full-stack developers in constructing an
integrated customer support platform. It exercises real-time WebSocket protocol
management, connection state and agent presence synchronization, finite state
machines for ticket lifecycles, full-text knowledge retrieval, and payment
integration for priority support tiers.

Core System Architecture
------------------------

A production-grade support platform coordinates seven core domain modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Embeddable Chat Widget**
     - Provide a lightweight, cross-origin client widget that tracks visitor
       page context, collects pre-chat details, and maintains socket sessions.
     - ``VisitorSession``, ``WidgetConfig``, ``PreChatIntake``
   * - **Knowledge Base & Deflection**
     - Deliver categorized help articles and run dynamic search deflection
       while visitors type, resolving common queries before queuing agents.
     - ``KnowledgeArticle``, ``Category``, ``ArticleFeedback``
   * - **Live Chat Engine & Presence**
     - Maintain bidirectional WebSocket channels, broadcast agent availability
       (Online, Busy, Away), and dispatch conversations via round-robin queues.
     - ``ChatRoom``, ``ChatMessage``, ``AgentPresence``, ``CannedResponse``
   * - **Helpdesk Ticket Engine**
     - Manage the asynchronous support lifecycle, department triage, ticket
       assignments, and threaded communications.
     - ``Ticket``, ``TicketMessage``, ``InternalStaffNote``, ``Attachment``
   * - **SLA Monitor & Paid Tiers**
     - Enforce response time guarantees (e.g., 15-minute response for paid
       tickets vs. 4-hour community queue) and track deadline countdowns.
     - ``SlaPolicy``, ``PaidTicketPlan``, ``SlaBreachLog``
   * - **Agent Workspace & Triage**
     - Empower support agents with multi-tab conversation interfaces, canned
       snippet shortcuts, and private internal notes hidden from customers.
     - ``AgentWorkspace``, ``DepartmentQueue``, ``TicketAssignment``
   * - **CSAT Surveys & Reporting**
     - Capture 1-to-5 star customer satisfaction ratings post-resolution and
       render daily inflow versus closed ticket trend charts.
     - ``CsatSurvey``, ``DailyTicketReport``, ``AgentPerformanceMetric``

Visitor Widget and Context Tracking
-----------------------------------

The client-facing interface is an embeddable JavaScript widget running in an
isolated sandbox (or shadow DOM) on the host website:

- **Session Continuity**: Generates a persistent cryptographic session token
  stored in ``localStorage``, allowing visitors to navigate across different pages
  without dropping their active WebSocket connection or chat history.
- **Contextual Telemetry**: Automatically transmits the visitor's current page URL,
  referring site, browser user-agent, operating system, and IP-derived timezone.
- **Pre-Chat Intake Form**: Captures the visitor's full name, email address, and
  target department (e.g., *Technical Support*, *Billing*, *Sales*) before opening
  the socket queue.

Knowledge Base and Deflection Engine
------------------------------------

To protect support staff from repetitive questions, the platform implements
**dynamic self-service deflection**:

1. When a visitor types a question into the chat widget or ticket creation form,
   a debounced background request queries the knowledge base index.
2. The top three most relevant articles (e.g., *Account & Billing*,
   *API & Webhooks*, *Troubleshooting Guides*) are presented immediately above
   the input box.
3. If the visitor clicks "This solved my issue," the session closes without
   engaging an agent, incrementing the article's deflection score.
4. Each article includes a binary feedback prompt (*"Was this helpful?"*),
   alerting administrators to outdated or unclear documentation.

Live Chat Engine and Presence Management
----------------------------------------

The live chat service operates over WebSockets (with HTTP long-polling fallback):

.. code-block:: text

   Visitor Widget (WS Client) <──> WebSocket Gateway <──> Agent Workspace (WS Client)
                                         │
                                   Redis Pub/Sub
                                  (Presence & State)

- **Agent Presence Heartbeats**: Agents send a heartbeat ping every 30 seconds.
  If two consecutive heartbeats fail, the Redis presence tracker transitions the
  agent from ``ONLINE`` to ``OFFLINE``.
- **Concurrency Capacities**: Each agent has a configured maximum concurrent
  chat limit (e.g., 3 active chats). When an agent reaches capacity, their
  state switches to ``BUSY``, and subsequent inbound chats queue for the next
  available representative.
- **Routing Algorithm**: Inbound conversations are assigned using **Round-Robin
  with Capacity Check** or **Least-Active Routing** within the selected
  department.
- **In-Chat Features**:

  - Real-time typing indicators (*"Agent Sarah is typing..."*).
  - Message delivery and read receipts.
  - Canned responses triggered by keyboard shortcodes (e.g., ``#refund`` expands
    into standard refund policy instructions).
  - Supervisor whisper mode: private internal notes between team leads and junior
    agents inside an active session.

Ticket Lifecycle State Machine
------------------------------

When a visitor initiates contact outside operating hours, requests asynchronous
follow-up, or presents a bug requiring engineering escalation, the conversation
converts into a **Support Ticket**:

.. list-table:: Support Ticket State Machine
   :header-rows: 1
   :widths: 16 16 34 34

   * - Source State
     - Target State
     - Trigger / Event
     - System Invariants & Actions
   * - ``NEW``
     - ``OPEN``
     - Ticket assigned to an agent or queue.
     - First-response SLA timer begins ticking; notification sent to agent.
   * - ``OPEN``
     - ``PENDING``
     - Agent replies asking for details.
     - SLA pause flag activated; waiting for customer reply.
   * - ``PENDING``
     - ``OPEN``
     - Customer submits requested info.
     - SLA timer resumes; ticket flagged as updated in agent queue.
   * - ``OPEN``
     - ``RESOLVED``
     - Agent provides solution and marks solved.
     - Resolution time recorded; automated CSAT survey triggered to customer.
   * - ``RESOLVED``
     - ``CLOSED``
     - Customer confirms fix or 48h timeout.
     - Ticket locked against further edits; audit metrics persisted.
   * - ``RESOLVED``
     - ``REOPENED``
     - Customer replies within 48h window.
     - Moves back to ``OPEN``; alerts assigned agent of recurrence.

Paid Tickets and Guaranteed SLAs
--------------------------------

The system supports a tiered customer support model:

- **Free / Community Tier**: Best-effort queue with a 4-hour to 24-hour first
  response target.
- **Active Paid Tickets Tier**: Monitored with strict SLA timers (e.g., 15-minute
  first response and 4-hour resolution commitment). Paid tickets bypass standard
  queues, display an illuminated priority badge on the agent dashboard, and
  escalate to team leads when 75% of the SLA window elapses without agent action.

Payment processing (e.g., via Stripe or PayPal webhooks) creates an authenticated
paid entitlement before granting access to premium priority queues.

Staff Workspace and Private Notes
---------------------------------

Support staff manage inbound communication from a unified triage dashboard:

- **Dual-Visibility Threading**: Messages within a ticket are flagged as either
  ``PUBLIC`` (visible to the customer via portal and email) or ``PRIVATE_NOTE``
  (rendered with a highlighted amber background, accessible strictly to
  authenticated staff).
- **Collision Detection**: Shows when another agent is actively viewing or typing
  a response on the same ticket, preventing duplicate customer replies.
- **Department Transfer**: Reassigns ticket ownership with a mandatory handover
  note explaining previous diagnostic steps.

Domain Data Model
-----------------

Below is a relational schema representing the live chat and ticketing entities:

.. code-block:: sql

   -- User and Staff Accounts
   CREATE TABLE users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       email VARCHAR(120) UNIQUE NOT NULL,
       full_name VARCHAR(100) NOT NULL,
       role VARCHAR(20) NOT NULL DEFAULT 'CUSTOMER', -- 'CUSTOMER', 'AGENT', 'ADMIN'
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Departments
   CREATE TABLE departments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(50) UNIQUE NOT NULL,
       is_active BOOLEAN NOT NULL DEFAULT TRUE
   );

   -- Live Chat Sessions
   CREATE TABLE chat_sessions (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       visitor_token VARCHAR(64) NOT NULL,
       visitor_name VARCHAR(100) NOT NULL,
       visitor_email VARCHAR(120) NOT NULL,
       department_id UUID REFERENCES departments(id),
       assigned_agent_id UUID REFERENCES users(id),
       status VARCHAR(20) NOT NULL DEFAULT 'QUEUED', -- 'QUEUED', 'ACTIVE', 'ENDED'
       page_url TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
       ended_at TIMESTAMPTZ
   );

   -- Chat Messages
   CREATE TABLE chat_messages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       session_id UUID NOT NULL REFERENCES chat_sessions(id) ON DELETE CASCADE,
       sender_type VARCHAR(15) NOT NULL, -- 'VISITOR', 'AGENT', 'SYSTEM'
       sender_id UUID REFERENCES users(id),
       content TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Helpdesk Tickets
   CREATE TABLE tickets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       ticket_number VARCHAR(20) UNIQUE NOT NULL,
       customer_id UUID REFERENCES users(id),
       department_id UUID NOT NULL REFERENCES departments(id),
       assigned_agent_id UUID REFERENCES users(id),
       status VARCHAR(20) NOT NULL DEFAULT 'NEW',
       priority VARCHAR(15) NOT NULL DEFAULT 'MEDIUM', -- 'LOW', 'MEDIUM', 'HIGH', 'PAID_URGENT'
       is_paid BOOLEAN NOT NULL DEFAULT FALSE,
       subject VARCHAR(200) NOT NULL,
       first_response_due_at TIMESTAMPTZ,
       first_responded_at TIMESTAMPTZ,
       resolved_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Ticket Messages and Internal Notes
   CREATE TABLE ticket_messages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       ticket_id UUID NOT NULL REFERENCES tickets(id) ON DELETE CASCADE,
       author_id UUID NOT NULL REFERENCES users(id),
       is_internal_note BOOLEAN NOT NULL DEFAULT FALSE,
       content TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

   -- Customer Satisfaction Surveys
   CREATE TABLE csat_surveys (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       ticket_id UUID UNIQUE REFERENCES tickets(id),
       chat_session_id UUID UNIQUE REFERENCES chat_sessions(id),
       rating INT NOT NULL CHECK (rating BETWEEN 1 AND 5),
       feedback_comment TEXT,
       created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
   );

Real-Time WebSocket Protocol and REST API
-----------------------------------------

The system exposes both WebSocket event contracts and REST management endpoints:

.. list-table:: Core WebSocket Events
   :header-rows: 1
   :widths: 20 20 60

   * - Event Name
     - Direction
     - Payload & Behavior
   * - ``visitor:join_queue``
     - Client &rarr; Server
     - Token, visitor details, department ID. Places session in queue.
   * - ``agent:assign_chat``
     - Server &rarr; Agent
     - Session ID and pre-chat intake data. Opens tab in agent workspace.
   * - ``chat:message``
     - Bidirectional
     - Session ID, content, timestamp, and client idempotency key.
   * - ``chat:typing``
     - Bidirectional
     - Session ID and boolean status. Renders typing bubble.
   * - ``agent:presence_update``
     - Agent &rarr; Server
     - Agent ID and state (``ONLINE``, ``BUSY``, ``AWAY``).

.. list-table:: Primary REST Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Pattern
     - Action & Validation
   * - ``GET``
     - ``/api/v1/kb/search?q={query}``
     - Typeahead article search for widget deflection.
   * - ``POST``
     - ``/api/v1/tickets``
     - Create support ticket from widget form or email parser.
   * - ``PATCH``
     - ``/api/v1/tickets/{id}/status``
     - Transition ticket state with SLA timer updates.
   * - ``POST``
     - ``/api/v1/tickets/{id}/messages``
     - Post reply or internal note with email notification trigger.
   * - ``POST``
     - ``/api/v1/csat``
     - Submit post-resolution rating (1 to 5 stars).
   * - ``GET``
     - ``/api/v1/reports/daily-trends``
     - Aggregated inflow vs. closed ticket metrics for charts.

Implementation Stages
---------------------

Build this application in three vertical slices:

Stage 1: Synchronous MVP (Widget to Agent Chat)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Embeddable widget capturing name, email, and opening a WebSocket channel.
2. Agent workspace receiving live chat requests and broadcasting agent status.
3. Bidirectional text message delivery with reconnection support.
4. Basic ticket creation when an agent is marked offline.

Stage 2: Helpdesk Core & Knowledge Base
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Full-text search knowledge base with dynamic deflection in the widget.
2. Complete ticket finite state machine with email notification dispatch.
3. Multi-chat tabs, canned response shortcodes, and private staff notes.
4. Daily inflow versus closed ticket reporting charts.

Stage 3: Enterprise Operations & Paid SLAs
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Paid ticket subscription billing (Stripe / PayPal webhook validation).
2. Background SLA breach monitoring with automated supervisor notifications.
3. Post-chat and post-ticket CSAT surveys with sentiment tracking.
4. Role-based administration controls (Super Admin, Team Lead, Agent, Customer).

Verification and Concurrency Edge Cases
---------------------------------------

During testing, verify these critical operational scenarios:

1. **Abrupt Socket Disconnections**:
   Verify that if a visitor closes their browser without clicking "End Chat,"
   the server detects the ping timeout, marks the session abandoned after 60
   seconds, and automatically files the transcript as an offline ticket.
2. **Duplicate Message Prevention**:
   Verify that network retries on mobile connections supply an ``idempotency_key``,
   preventing duplicate chat bubbles from appearing in the client UI.
3. **Internal Note Isolation**:
   Verify that `ticket_messages` with ``is_internal_note = true`` are never
   transmitted to the customer-facing API or email notification payloads.
4. **SLA Clock Pausing**:
   Confirm that when a ticket transitions to ``PENDING`` (waiting on customer),
   the SLA timer pauses so that customer response delays do not penalize agent
   performance metrics.

Related Topics
--------------

- :doc:`full_stack_projects`: Additional practice projects categorized by difficulty.
- :doc:`garage_management_system`: Full-stack workshop management with job cards and parts inventory.
- :doc:`../system_analysis_and_design/event_driven_systems`: Event-driven messaging, queues, and pub/sub delivery.
- :doc:`../backend/rest_api_design_patterns`: REST API best practices, pagination, and structured error responses.
- :doc:`../software_testing/user_acceptance_testing`: User acceptance test designs for customer-facing systems.
