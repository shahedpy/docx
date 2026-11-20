.. _chat-rooms-portal:

Chat Rooms and Private Messaging Portal
=======================================

.. figure:: assets/chat-rooms-portal-architecture.svg
   :alt: Architectural diagram of a real-time chat platform illustrating client WebSocket gateways, Redis Pub/Sub distributed message fanout, public and private group rooms, 1-on-1 direct chats, voice notes, ephemeral presence, and moderation complaints.
   :align: center
   :width: 100%
   :class: topic-infographic

   A scalable real-time messaging architecture unifies WebSocket gateways, Redis Pub/Sub horizontal fanout, group channels, direct messaging, voice notes, and moderation workflows.

Overview
--------

A Chat Rooms and Private Messaging Portal delivers real-time group communication and
peer-to-peer messaging for digital communities, campus hubs, hobby clubs, and remote
teams. Unlike asynchronous forums or email, real-time messaging demands sub-second
latency, persistent bidirectional communication channels, and synchronization of
ephemeral states such as online presence and live typing indicators.

Engineering a real-time messaging portal requires solving distributed systems challenges
beyond conventional REST backends:

- **Stateful WebSocket Connection Management**: Managing thousands of concurrent,
  long-lived duplex TCP connections across multiple server instances.
- **Horizontal Message Fanout**: Distributing incoming messages to room members across
  independent worker pods using an in-memory publish/subscribe broker (such as Redis
  Pub/Sub or RabbitMQ).
- **Dual Communication Modes**: Supporting both open public group discovery (channels
  that visitors can preview, join, and browse) and strictly permissioned private direct
  messaging (1-on-1 chats).
- **Rich Media and Voice Notes**: Streaming voice recordings with in-browser audio
  waveform visualization, shared files, and media storage without overwhelming the
  real-time WebSocket server memory.
- **Community Safety and Moderation**: Implementing rate-limiting throttles, content
  filters, and user abuse report ticketing ("Complaints" queue) to maintain community health.

This blueprint guides full-stack developers in architecting a high-throughput,
reconnect-safe real-time communication platform.

Core System Architecture
------------------------

A production chat rooms and messaging portal coordinates six core modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Client Gateway & Transport**
     - Maintain persistent TLS WebSockets, handle authentication handshakes, manage
       heartbeat pings, and coordinate exponential backoff reconnection.
     - ``WebSocketSession``, ``ConnectionPool``, ``HeartbeatFrame``, ``AckReceipt``
   * - **Chat Rooms & Direct Messaging**
     - Manage public discovery channels, invitation-only private groups, deterministic
       1-on-1 direct chat pairings, and membership role permissions.
     - ``ChatRoom``, ``RoomMembership``, ``DirectConversation``, ``RolePermission``
   * - **Distributed Pub/Sub Fanout**
     - Distribute incoming messages across server pods, enforce monotonic message
       ordering using sequential IDs, and coordinate push alerts for offline users.
     - ``PubSubTopic``, ``MessageRecord``, ``PushNotificationQueue``, ``UnreadCounter``
   * - **Ephemeral State & Presence**
     - Track live user availability (Online, Away, Offline), broadcast debounced typing
       indicators with TTL expiration, and discover nearby users via geospatial queries.
     - ``UserPresence``, ``TypingBroadcast``, ``GeoLocationIndex``, ``LastSeenTimestamp``
   * - **Audio Voice Notes & Media Vault**
     - Capture and compress voice audio clips, generate normalized waveform visualization
       peaks, and issue pre-signed direct S3 upload URLs for shared files.
     - ``AudioClip``, ``WaveformEnvelope``, ``SharedMediaFile``, ``StoragePresignedUrl``
   * - **Moderation & Abuse Complaints**
     - Collect user abuse reports, enforce token-bucket spam throttles, and provide
       moderation tools (channel mute, member kick, shadowban, permanent ban).
     - ``AbuseComplaint``, ``ModerationAction``, ``SpamThrottleRate``, ``WordFilterRule``

Real-Time Transport, WebSockets, and Distributed Pub/Sub
--------------------------------------------------------

The communication spine of the application relies on full-duplex WebSockets backed by
an in-memory message broker:

- **Authentication Handshake**: Clients initiate a standard HTTP ``GET`` request with
  an ``Upgrade: websocket`` header, passing a JSON Web Token (JWT) either via an
  authorization query parameter or secure session cookie. The gateway validates the token,
  extracts user identity, and registers the connection into an in-memory session pool.
- **Redis Pub/Sub for Cross-Node Messaging**: A single server node cannot sustain tens of
  thousands of concurrent socket connections. When multiple WebSocket worker instances run
  behind an application load balancer:

  1. Client Alice connects to Pod 1.
  2. Client Bob connects to Pod 2.
  3. When Alice sends a message to Room `#general`, Pod 1 publishes the message payload
     to a Redis channel topic: ``room:general``.
  4. All subscribed server pods (including Pod 2) receive the published frame and
     deliver it down to their locally connected socket clients.

- **Monotonic Ordering and Deduplication**: To eliminate duplicate messages caused by
  flaky mobile connections, clients generate a temporary ``client_msg_id`` (UUIDv4).
  The server assigns an authoritative, monotonically increasing time-sortable identifier
  (such as a ULID or Snowflake ID) upon database commit. Clients deduplicate incoming
  frames using this monotonic ID.

Chat Rooms, Channel Access Control, and 1-on-1 Direct Chats
-----------------------------------------------------------

The portal separates group spaces from private one-on-one dialogs:

- **Public Community Rooms**: Visible in the public channel directory (e.g., `#university-lobby`,
  `#tech-talk`). Non-members can preview recent chat history before clicking the
  *Join Group* button.
- **Private / Password-Protected Rooms**: Hidden from public listings. Joining requires
  an explicit member invitation or an access key token.
- **1-on-1 Direct Messaging (DMs)**: Private conversations between two users. Direct
  channels are deterministically identified using sorted user UUIDs:

  .. code-block:: text

     dm_channel_key = "dm:" + min(user_a, user_b) + "_" + max(user_a, user_b)

  This deterministic pairing guarantees that neither user can create duplicate parallel
  private threads for the same conversation.
- **Granular Room Roles**:

  - *Owner*: Can delete the channel, transfer ownership, and promote administrators.
  - *Admin*: Can edit room metadata, manage membership, and appoint moderators.
  - *Moderator*: Can delete abusive messages and issue temporary user mutes or kicks.
  - *Member*: Standard read and write posting privileges.
  - *Guest / Muted*: Read-only access; text input box is disabled.

Ephemeral Presence, Typing Indicators, and Nearby Discovery
-----------------------------------------------------------

Real-time user engagement depends on accurate, low-overhead ephemeral states:

- **Heartbeat Daemon and Presence Sets**: Each active client sends a lightweight ``PING``
  frame every 30 seconds. The server updates a Redis key with a 45-second Time-To-Live (TTL):

  .. code-block:: text

     SET presence:user_123 "ONLINE" EX 45

  If the client disconnects or loses connectivity, Redis automatically expires the key.
  A presence worker detects the expiration and broadcasts an ``OFFLINE`` update to the
  user's mutual contacts and shared room members.
- **Debounced Live Typing Indicators**: When a user types in the input box, the client
  dispatches a ``TYPING_START`` event debounced to at most once every 3 seconds. The server
  relays the indicator with a 3-second auto-clearing timer, preventing permanent "user is
  typing" visual glitches if a user closes their tab mid-sentence.
- **Nearby Users Geolocation Discovery**: Users can optionally share coarse geographic
  coordinates. Using Redis Geospatial indexes (``GEOADD user_locations lon lat user_id``),
  the backend executes ``GEORADIUS`` queries to discover active community members within
  a configurable radius (e.g., 5 km), fostering localized campus or city chat groups.

Voice Notes, Audio Player, and Media Pipeline
---------------------------------------------

Modern chat requires rich media communication without choking WebSocket throughput:

- **Browser Audio Recording**: Clients record voice clips via the Web Audio / MediaStream
  Recording API, encoding the stream into an efficient Opus audio container (``audio/webm; codecs=opus``).
- **Normalized Waveform Extraction**: During recording or preprocessing, the client
  extracts an array of 50 to 100 normalized amplitude peaks (values between 0.0 and 1.0).
  This peak metadata is attached to the message payload, enabling the receiver's UI to
  render an interactive seekable audio waveform instantly without downloading the entire
  audio binary first.
- **Direct-to-S3 Presigned Uploads**: Large media attachments (images, voice notes, PDFs)
  never travel through WebSocket server memory. Clients request a short-lived HTTP
  presigned ``PUT`` URL, upload the file directly to object storage (S3 / MinIO), and
  send only the resulting media URL and metadata through the WebSocket channel.

Community Moderation, Abuse Complaints, and Safety Controls
-----------------------------------------------------------

Public communication platforms require proactive moderation tooling:

- **Abuse Complaints Desk**: Any user can submit a report against an offending message or
  profile, selecting violation categories (*Spam*, *Harassment*, *Inappropriate Content*).
  Reports are queued in a back-office moderation dashboard displaying the reported message
  snippet along with preceding chat context.
- **Token-Bucket Spam Throttling**: The gateway applies a token-bucket rate limiter per
  user session (e.g., maximum burst of 5 messages per 3 seconds). Users who exceed the
  threshold receive a ``429 Too Many Requests`` socket warning and are temporarily muted.
- **Moderator Enforcement**: Moderators can trigger:

  - *Message Deletion*: Broadcasts a tombstone frame replacing message content with
    *This message was deleted by a moderator*.
  - *Mute / Kick*: Temporarily revokes a user's write privileges or ejects them from the room.
  - *Shadowban*: Offending user messages appear successfully delivered to themselves but are
    silently discarded from broadcast to other room participants.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the core chat portal:

.. code-block:: sql

   -- User Profiles and Geolocation
   CREATE TABLE users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       username VARCHAR(50) NOT NULL UNIQUE,
       email VARCHAR(255) NOT NULL UNIQUE,
       display_name VARCHAR(100) NOT NULL,
       avatar_url TEXT,
       bio TEXT,
       last_seen_at TIMESTAMPTZ,
       is_online BOOLEAN NOT NULL DEFAULT FALSE,
       latitude NUMERIC(9, 6),
       longitude NUMERIC(9, 6),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Chat Rooms (Public & Private Channels)
   CREATE TABLE chat_rooms (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL,
       slug VARCHAR(120) NOT NULL UNIQUE,
       description TEXT,
       cover_image_url TEXT,
       avatar_url TEXT,
       is_private BOOLEAN NOT NULL DEFAULT FALSE,
       created_by UUID NOT NULL REFERENCES users(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Channel Membership and Permissions
   CREATE TABLE room_members (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       room_id UUID NOT NULL REFERENCES chat_rooms(id) ON DELETE CASCADE,
       user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       role VARCHAR(20) NOT NULL DEFAULT 'MEMBER' CHECK (role IN ('OWNER', 'ADMIN', 'MODERATOR', 'MEMBER', 'MUTED')),
       joined_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_room_member UNIQUE (room_id, user_id)
   );

   -- 1-on-1 Direct Conversations
   CREATE TABLE direct_conversations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       participant_one_id UUID NOT NULL REFERENCES users(id),
       participant_two_id UUID NOT NULL REFERENCES users(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT uq_dm_pair UNIQUE (participant_one_id, participant_two_id),
       CONSTRAINT chk_user_order CHECK (participant_one_id < participant_two_id)
   );

   -- Persistent Message Archive (Partition-Friendly by Created Date)
   CREATE TABLE messages (
       id VARCHAR(30) PRIMARY KEY, -- Monotonic ULID or Snowflake ID
       room_id UUID REFERENCES chat_rooms(id) ON DELETE CASCADE,
       direct_conversation_id UUID REFERENCES direct_conversations(id) ON DELETE CASCADE,
       sender_id UUID NOT NULL REFERENCES users(id),
       content TEXT,
       message_type VARCHAR(20) NOT NULL DEFAULT 'TEXT' CHECK (message_type IN ('TEXT', 'AUDIO', 'IMAGE', 'FILE', 'SYSTEM')),
       is_deleted BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT chk_destination CHECK (
           (room_id IS NOT NULL AND direct_conversation_id IS NULL) OR
           (room_id IS NULL AND direct_conversation_id IS NOT NULL)
       )
   );

   -- Media Attachments and Audio Waveforms
   CREATE TABLE message_attachments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       message_id VARCHAR(30) NOT NULL REFERENCES messages(id) ON DELETE CASCADE,
       file_url TEXT NOT NULL,
       file_type VARCHAR(50) NOT NULL,
       file_size_bytes BIGINT NOT NULL,
       duration_seconds NUMERIC(5, 2), -- Populated for voice clips
       waveform_data JSONB,            -- Array of normalized amplitude floats [0.1, 0.4, 0.9, ...]
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- User Abuse Complaints and Moderation
   CREATE TABLE abuse_complaints (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       reporter_id UUID NOT NULL REFERENCES users(id),
       reported_user_id UUID NOT NULL REFERENCES users(id),
       message_id VARCHAR(30) REFERENCES messages(id),
       reason_category VARCHAR(50) NOT NULL CHECK (reason_category IN ('SPAM', 'HARASSMENT', 'HATE_SPEECH', 'INAPPROPRIATE_MEDIA')),
       notes TEXT,
       status VARCHAR(20) NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'RESOLVED', 'DISMISSED')),
       action_taken VARCHAR(50),
       resolved_by UUID REFERENCES users(id),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core Protocols: REST API and WebSocket Events
---------------------------------------------

Primary REST endpoints handle account management, media uploads, and message history:

.. list-table:: Primary REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/rooms``
     - List public discoverable chat rooms with member counts and preview status.
   * - ``POST``
     - ``/api/v1/rooms/{id}/join``
     - Authenticated user joins a public chat room.
   * - ``GET``
     - ``/api/v1/rooms/{id}/messages``
     - Retrieve paginated message history using cursor parameters (``?before={ulid}&limit=50``).
   * - ``POST``
     - ``/api/v1/media/presign-upload``
     - Request temporary S3 presigned PUT URL for audio voice clips and images.
   * - ``GET``
     - ``/api/v1/users/nearby``
     - Query nearby active users based on geographic coordinates (``?lat=X&lng=Y&radius=5``).
   * - ``POST``
     - ``/api/v1/complaints``
     - Submit an abuse complaint against an offending user or message.

Real-time interactions travel over the active WebSocket channel:

.. list-table:: Core WebSocket Event Payloads
   :header-rows: 1
   :widths: 20 20 60

   * - Event Name
     - Direction
     - Payload Structure and Intent
   * - ``JOIN_ROOM``
     - Client &rarr; Server
     - ``{"room_id": "uuid"}``: Subscribes socket to target room's message topic.
   * - ``SEND_MESSAGE``
     - Client &rarr; Server
     - ``{"room_id": "uuid", "client_msg_id": "uuid", "content": "hello", "type": "TEXT"}``
   * - ``MSG_ACK``
     - Server &rarr; Client
     - ``{"client_msg_id": "uuid", "server_msg_id": "ulid", "status": "DELIVERED"}``
   * - ``NEW_MESSAGE``
     - Server &rarr; Client
     - Broadcast to all subscribers containing serialized message, sender avatar, and timestamp.
   * - ``TYPING_SIGNAL``
     - Bi-directional
     - ``{"room_id": "uuid", "user_id": "uuid", "is_typing": true}`` (3s auto-expiry).
   * - ``PRESENCE_UPDATE``
     - Server &rarr; Client
     - ``{"user_id": "uuid", "status": "ONLINE"|"OFFLINE"}`` broadcast to contacts.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: WebSocket Gateway, Room Directory, and Direct Messages
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Authentication handshake and WebSocket connection lifecycle management.
2. Channel management: creating public rooms and listing active conversations.
3. In-memory room subscription broadcasting with message persistence.
4. Direct messaging (1-on-1 private chat) using deterministic channel keys.
5. Optimistic client UI message rendering with pending delivery checkmarks.

Stage 2: Distributed Redis Pub/Sub, Ephemeral Presence, and Voice Clips
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Multi-pod Redis Pub/Sub fanout architecture for zero-downtime horizontal scaling.
2. Ephemeral user presence daemon (heartbeat pings, online/away status, auto-expiry).
3. Live typing indicator broadcasting with debounce filters.
4. In-browser audio recording with Opus compression and waveform extraction.
5. Direct-to-S3 presigned media upload pipeline and playback player.

Stage 3: Nearby Community Discovery, Moderation Desk, and Push Alerts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Geospatial indexing using Redis ``GEOADD``/``GEORADIUS`` for nearby user discovery.
2. User abuse reporting ("Complaints") system with moderation triage queue.
3. Token-bucket rate limiting to prevent automated spam floods.
4. Channel moderation actions: message tombstoning, room kicks, and user mutes.
5. WebPush / Firebase Cloud Messaging (FCM) fallback for offline recipients.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a real-time messaging implementation, test these critical distributed
communication constraints:

1. **At-Least-Once Delivery and Client Deduplication**:
   Simulate an abrupt mobile network drop immediately after sending a message. When
   the client reconnects and retries sending the same payload with the identical
   ``client_msg_id``, the server must recognize the key and avoid inserting duplicate
   records in the database.
2. **Cursor Pagination Under Active Influx**:
   Verify that message history pagination uses cursor-based queries (e.g.,
   ``WHERE id < :cursor_ulid ORDER BY id DESC LIMIT 50``) rather than SQL ``OFFSET``.
   Under high incoming message volume, offset pagination causes messages to shift between
   pages, producing skipped or duplicate entries on the client.
3. **Socket Reconnect Presence Flapping**:
   Simulate rapid page reloads or momentary WiFi handoffs. Ensure the presence system
   incorporates a brief grace period (e.g., 5 seconds) before broadcasting an ``OFFLINE``
   event to prevent presence indicator flickering across mutual contacts.
4. **WebSocket Memory Isolation During Media Uploads**:
   Stress test concurrent transfers of large image and audio attachments. Confirm that
   media payloads bypass the WebSocket gateway entirely via direct S3 pre-signed URLs,
   preventing Node.js or Python socket worker memory exhaustion.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`live_support_chat_system`: Customer service live chat desks, ticketing, and CSAT metrics.
- :doc:`project_management_system`: Work management boards, task assignments, and time logs.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency, and status codes.
- :doc:`../networking/latency_throughput_bandwidth`: Network latency, WebSocket connection overhead, and throughput.
- :doc:`../software_testing/api_testing/index`: Functional testing for WebSocket and REST APIs.

