.. _social-network-platform:

Social Network and Community Platform
=====================================

.. figure:: assets/social-network-platform-architecture.svg
   :alt: Architectural diagram of a scalable social network and community platform illustrating hybrid feed fanout, bidirectional social graph traversal, real-time messaging, ephemeral stories, and ad monetization.
   :align: center
   :width: 100%
   :class: topic-infographic

   A distributed social network platform coordinates hybrid feed fan-out (push/pull), bidirectional social graphs, real-time presence heartbeats, 24-hour ephemeral stories, and sponsored post interleaving.

Overview
--------

A Social Network and Community Platform coordinates user relationships, multimedia content
distribution, real-time communication, and discovery algorithms at scale. Whether structured
as a close-knit friend network (like Facebook), a public broadcast stream (like Twitter/X),
a media-first showcase (like Instagram), or a federated instance (like Mastodon/ActivityPub),
social platforms represent one of the most demanding archetypes in distributed systems
engineering.

At their foundation, social networks exhibit extreme **read-to-write skew** combined with
spiky write bursts:

- **Feed Fan-out Problem**: When a user posts a photo or status update, that content must
  rapidly appear in the timelines of hundreds, thousands, or millions of followers with
  sub-100ms retrieval latency.
- **Dual Graph Topologies**: Supporting both **bidirectional mutual friendships** (requiring
  mutual approval and symmetric privacy boundaries) and **unidirectional follower graphs**
  (for public creators, business pages, and community channels).
- **Ephemeral 24-Hour Stories**: High-engagement, auto-expiring media clips with strict
  time-to-live (TTL) lifecycle policies, real-time viewer counters, and edge-cached video delivery.
- **Real-Time Presence and Messaging**: A persistent WebSocket layer delivering instant direct
  messages, typing indicators, and online presence heartbeats without overloading backend state.
- **Content Discovery and Link Scraping**: Asynchronous unfurling of OpenGraph metadata for
  shared external URLs, hashtag indexing, and recommendation heuristics (e.g., Adamic-Adar
  friend suggestion scoring).
- **Ad Monetization and Sponsored Feeds**: Interleaving targeted sponsored posts and boosted
  community updates into organic feeds while managing budget pacing and click-through metrics.

This blueprint details the architectural patterns, database schemas, caching topologies, and
concurrency edge cases required to build an enterprise-grade social networking service.

Core System Architecture
------------------------

A production social networking engine unifies six primary functional subsystems:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **News Feed & Timeline**
     - Coordinate fanout-on-write for standard users, fanout-on-read for high-follower hotkeys,
       cursor pagination, and reverse-chronological or ranked feed generation.
     - ``Post``, ``FeedTimeline``, ``FanoutWorker``, ``TimelineCursor``, ``RankingScore``
   * - **Social Graph & Relations**
     - Manage bidirectional friendship requests (pending, accepted, blocked), unidirectional
       page follows, and friends-of-friends graph traversal recommendations.
     - ``User``, ``Friendship``, ``FollowEdge``, ``BlockList``, ``MutualFriendScore``
   * - **Composer & Media Pipeline**
     - Validate post text, parse ``#hashtags`` and ``@mentions``, unfurl OpenGraph external URLs,
       and transcode images and videos into multi-bitrate responsive formats.
     - ``PostDraft``, ``MediaAttachment``, ``OpenGraphPreview``, ``HashtagIndex``, ``Mention``
   * - **Ephemeral Stories**
     - Ingest 24-hour photo and video clips, track unique viewers via probabilistic HyperLogLog
       counters, and purge media assets upon TTL expiry.
     - ``StoryClip``, ``StoryTray``, ``StoryViewerSet``, ``HyperLogLogCounter``, ``TtlWorker``
   * - **Real-Time Chat & Presence**
     - Maintain persistent WebSocket connections, distribute messages via Redis Pub/Sub, track
       active status via 30-second TTL heartbeats, and broadcast typing events.
     - ``DirectMessage``, ``ConversationRoom``, ``PresenceHeartbeat``, ``TypingIndicator``
   * - **Ad Monetization & Boosts**
     - Coordinate boosted posts, business page promotion, digital wallet escrow, frequency-capped
       sponsored post feed interleaving, and impression tracking.
     - ``AdCampaign``, ``BoostedPost``, ``WalletAccount``, ``ImpressionLog``, ``ClickEvent``

Hybrid Feed Fanout Architecture (Push vs. Pull)
-----------------------------------------------

Feed generation is the critical performance bottleneck of any social platform. A pure "fanout-on-write"
or pure "fanout-on-read" architecture collapses under real-world traffic profiles:

.. list-table:: Comparison of Timeline Fan-out Strategies
   :header-rows: 1
   :widths: 20 40 40

   * - Architectural Pattern
     - Primary Advantages
     - Scaling Limitations & Failure Modes
   * - **Fanout-on-Write**
       *(Push Model)*
     - Reading timelines is an ultra-fast :math:`O(1)` Redis lookup. Users fetch pre-computed
       sorted sets (`ZREVRANGEBYSCORE`) with negligible database query load.
     - **The Celebrity Problem**: When an influencer with 5 million followers publishes a post,
       the system must write 5 million keys into Redis. Queues back up, delaying delivery.
   * - **Fanout-on-Read**
       *(Pull Model)*
     - Publishing a post requires only a single database write. Zero background fan-out workers
       needed at write time.
     - **The Aggregation Penalty**: Reading a feed requires querying every followed account,
       sorting results in application memory, and resolving pagination, causing high latency.
   * - **Hybrid Fanout**
       *(Production Standard)*
     - Balances write amplification and read latency by partitioning users based on follower counts.
     - Requires coordinating two ingestion paths and merging results at query time.

The Hybrid Fan-out Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The production hybrid feed pipeline operates as follows:

1. **Standard Authors (< 25,000 Followers)**:

   - The system executes **Fanout-on-Write**.
   - An asynchronous message queue worker pushes the ``post_id`` into the Redis Sorted Set
     timeline of each follower:

     .. code-block:: text

        ZADD user:feed:{follower_id} {created_timestamp} {post_id}

   - Timelines are capped at 800 items using ``ZREMRANGEBYRANK user:feed:{id} 0 -801`` to bound
     memory usage.

2. **Celebrity Authors (> 25,000 Followers)**:

   - The system skips fanout-on-write to prevent write amplification thundering herds.
   - The post is stored exclusively in the author's personal published timeline:

     .. code-block:: text

        ZADD user:posts:{author_id} {created_timestamp} {post_id}

3. **Feed Retrieval & Merge Phase**:

   - When user :math:`U` requests their home feed, the API gateway retrieves:

     - The pre-computed timeline from ``user:feed:{U}`` (from normal friends);
     - The list of celebrity accounts :math:`U` follows;
     - The top items from each followed celebrity's ``user:posts:{author_id}``.

   - The feed service performs an in-memory :math:`k`-way merge sort on the retrieved post IDs,
     fetches post entity hydration from Redis string cache (``MGET post:{id1} post:{id2}``),
     and returns the page to the client in under 15ms.

Social Graph Modeling and Friend Recommendations
------------------------------------------------

A robust social graph models two distinct relationship primitives:

1. **Bidirectional Friendships**:
   A symmetric relationship between two users requiring an explicit lifecycle:
   ``REQUESTED → ACCEPTED`` (or ``DECLINED`` / ``BLOCKED``). Both parties share equal visibility
   into each other's friends-only posts.
2. **Unidirectional Follows**:
   An asymmetric relationship where User :math:`A` follows Public Creator or Page :math:`B`
   without requiring reciprocal approval.

Friend Recommendation Engine (Adamic-Adar Scoring)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To generate high-relevance "Friend Suggestions" (as seen in the right sidebar), the recommendation
worker performs a 2-hop graph traversal across common neighbors.

Simple common friend counting fails because popular hub users artificially inflate overlap scores.
Instead, the engine applies the **Adamic-Adar Index**, which assigns higher predictive weight to
shared mutual friends who have smaller total friend networks:

.. math::

   \text{Score}(u, v) = \sum_{w \in N(u) \cap N(v)} \frac{1}{\log |N(w)|}

Where:

- :math:`N(u)` represents the set of friends connected to user :math:`u`.
- :math:`N(v)` represents the set of friends connected to candidate :math:`v`.
- :math:`w` is a shared mutual friend connecting both users.
- :math:`|N(w)|` is the total degree (friend count) of mutual friend :math:`w`.

If user :math:`u` and candidate :math:`v` share a niche mutual friend with only 25 friends, that
connection contributes :math:`\frac{1}{\log(25)} \approx 0.72` to the score. If they share a campus
celebrity with 5,000 friends, that connection contributes only :math:`\frac{1}{\log(5000)} \approx 0.27`.
Candidates with existing pending requests or blocks are strictly filtered out before returning results.

Ephemeral 24-Hour Stories Engine
--------------------------------

The top stories carousel provides lightweight, ephemeral engagement:

- **24-Hour Strict Lifecycle**: Story media records are assigned an explicit expiration timestamp
  (:math:`\text{expires\_at} = \text{created\_at} + 24\,\text{hours}`). Redis keys for active
  stories are configured with a native TTL:

  .. code-block:: text

     SETEX story:active:{story_id} 86400 "{json_payload}"

- **Probabilistic Unique Viewer Counting (HyperLogLog)**:
  Calculating unique viewer counts for popular stories requires minimal memory using Redis
  HyperLogLog (`PFADD story:views:{story_id} {viewer_id}`). It provides 99% accuracy using only
  12 KB of memory per story, regardless of whether 100 or 1,000,000 users view it.
- **Detailed Viewer Auditing**: For the story creator's private viewer tray, a secondary Redis
  Set or PostgreSQL table stores chronological viewer records with read timestamps.
- **Automated Media Cleanup Worker**: A scheduled cleanup cron sweeps expired story rows from
  PostgreSQL and dispatches deletion jobs to AWS S3 / Cloud Storage to prevent storage cost leaks.

Real-Time Presence and Distributed WebSocket Chat
-------------------------------------------------

The persistent right-hand chat drawer provides direct peer-to-peer messaging and real-time
online status indicators:

.. list-table:: Real-Time State Mechanics
   :header-rows: 1
   :widths: 25 35 40

   * - Feature
     - Transport & Ingestion
     - State Storage & Expiration
   * - **Online Status Indicator**
     - Client emits a ping packet over WebSocket every 30 seconds.
     - Gateway updates Redis string key ``SET user:presence:{id} 1 EX 60``. A green dot renders
       if the key exists. Abrupt client disconnects expire cleanly in 60s.
   * - **Instant Direct Messages**
     - WebSocket text payload sent to API gateway node.
     - Gateway writes message to PostgreSQL, publishes to Redis channel ``chat:user:{recipient_id}``.
       The gateway node hosting recipient's WebSocket pushes frame immediately.
   * - **Typing Indicators**
     - Ephemeral WebSocket packet ``{"event": "typing", "peer_id": 42}``.
     - Not stored in disk. Broadcast via Redis Pub/Sub directly to the peer's active gateway session.

Domain Data Model
-----------------

Below is a normalized PostgreSQL schema implementing social graphs, feed posts, reactions,
stories, and ad billing:

.. code-block:: sql

   -- User Identities and Profiles
   CREATE TABLE users (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       username VARCHAR(50) NOT NULL UNIQUE,
       email VARCHAR(255) NOT NULL UNIQUE,
       password_hash VARCHAR(255) NOT NULL,
       full_name VARCHAR(100) NOT NULL,
       avatar_url TEXT,
       cover_photo_url TEXT,
       bio VARCHAR(300),
       is_verified BOOLEAN NOT NULL DEFAULT FALSE,
       follower_count INT NOT NULL DEFAULT 0,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Bidirectional Friendships (Mutual Relationships)
   CREATE TABLE friendships (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       requester_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       addressee_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       status VARCHAR(20) NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'ACCEPTED', 'DECLINED', 'BLOCKED')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       CONSTRAINT unique_friend_pair UNIQUE (requester_id, addressee_id),
       CONSTRAINT no_self_friendship CHECK (requester_id <> addressee_id)
   );

   CREATE INDEX idx_friendships_lookup ON friendships(requester_id, addressee_id, status);

   -- Unidirectional Follows (Creators & Pages)
   CREATE TABLE follows (
       follower_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       target_user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       PRIMARY KEY (follower_id, target_user_id),
       CONSTRAINT no_self_follow CHECK (follower_id <> target_user_id)
   );

   -- Posts, News Feed, and Content
   CREATE TABLE posts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       content TEXT NOT NULL,
       visibility VARCHAR(20) NOT NULL DEFAULT 'PUBLIC' CHECK (visibility IN ('PUBLIC', 'FRIENDS_ONLY', 'PRIVATE')),
       og_title TEXT,
       og_description TEXT,
       og_image_url TEXT,
       og_url TEXT,
       likes_count INT NOT NULL DEFAULT 0,
       comments_count INT NOT NULL DEFAULT 0,
       shares_count INT NOT NULL DEFAULT 0,
       is_boosted BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_posts_author_created ON posts(author_id, created_at DESC);

   -- Multimedia Attachments (Photos and Videos)
   CREATE TABLE post_media (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       post_id UUID NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
       media_type VARCHAR(20) NOT NULL CHECK (media_type IN ('IMAGE', 'VIDEO', 'AUDIO')),
       media_url TEXT NOT NULL,
       thumbnail_url TEXT,
       width INT,
       height INT,
       display_order INT NOT NULL DEFAULT 0
   );

   -- Post Reactions (Rich Reactions: LIKE, LOVE, HAHA, WOW, SAD, ANGRY)
   CREATE TABLE post_reactions (
       post_id UUID NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
       user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       reaction_type VARCHAR(20) NOT NULL CHECK (reaction_type IN ('LIKE', 'LOVE', 'HAHA', 'WOW', 'SAD', 'ANGRY')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       PRIMARY KEY (post_id, user_id)
   );

   -- Threaded Post Comments
   CREATE TABLE post_comments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       post_id UUID NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
       author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       parent_comment_id UUID REFERENCES post_comments(id) ON DELETE CASCADE,
       content TEXT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_post_comments_thread ON post_comments(post_id, created_at ASC);

   -- Ephemeral 24-Hour Stories
   CREATE TABLE stories (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       media_url TEXT NOT NULL,
       caption VARCHAR(200),
       views_count INT NOT NULL DEFAULT 0,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       expires_at TIMESTAMPTZ NOT NULL DEFAULT (CURRENT_TIMESTAMP + INTERVAL '24 hours')
   );

   CREATE INDEX idx_stories_active ON stories(author_id, expires_at) WHERE expires_at > CURRENT_TIMESTAMP;

   -- Real-Time Direct Chat Messages
   CREATE TABLE direct_messages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       sender_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       recipient_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       message_text TEXT NOT NULL,
       is_read BOOLEAN NOT NULL DEFAULT FALSE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_messages_pair ON direct_messages(sender_id, recipient_id, created_at DESC);

   -- Monetization: Boosted Posts & Ad Campaigns
   CREATE TABLE ad_campaigns (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       advertiser_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
       post_id UUID REFERENCES posts(id) ON DELETE CASCADE,
       daily_budget NUMERIC(10, 2) NOT NULL,
       total_spend NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'PAUSED', 'EXHAUSTED')),
       target_audience_json JSONB,
       impressions_count INT NOT NULL DEFAULT 0,
       clicks_count INT NOT NULL DEFAULT 0,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST and WebSocket API Endpoints
-------------------------------------

A production social networking backend exposes the following primary endpoints:

.. list-table:: Primary Social Network REST & WebSocket Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/feed/home``
     - Fetch user's home timeline with cursor-based pagination and merged celebrity posts.
   * - ``POST``
     - ``/api/v1/posts``
     - Publish a new post, trigger hashtag/mention extraction and async fan-out.
   * - ``POST``
     - ``/api/v1/friends/request``
     - Send a mutual friend invitation to another user.
   * - ``POST``
     - ``/api/v1/friends/{id}/accept``
     - Accept friend invitation, update friendship status, and link timelines.
   * - ``GET``
     - ``/api/v1/friends/suggestions``
     - Retrieve top friend recommendations computed via the Adamic-Adar graph algorithm.
   * - ``POST``
     - ``/api/v1/stories``
     - Upload a 24-hour ephemeral photo or video story clip.
   * - ``GET``
     - ``/api/v1/stories/tray``
     - Fetch the horizontal tray of unread stories grouped by friend.
   * - ``POST``
     - ``/api/v1/posts/{id}/reactions``
     - Toggle a rich reaction (LIKE, LOVE, WOW, etc.) with atomic counter updates.
   * - ``WS``
     - ``/ws/v1/messenger``
     - Persistent bidirectional connection for direct chats, typing events, and 30s pings.
   * - ``POST``
     - ``/api/v1/ads/boost-post``
     - Deduct funds from user wallet to schedule boosted feed placement.

Implementation Stages
---------------------

Construct this system in three progressive vertical slices:

Stage 1: Social Graph, Post Composer, and Chronological Feed
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. User authentication (JWT + refresh tokens) and profile dossier management.
2. Bidirectional friendship management (friend request, accept, decline, block).
3. Post composer supporting text, photo uploads to S3/CDN, and OpenGraph link unfurling.
4. Single-node Redis Sorted Set fan-out worker for chronological feed generation.
5. Post interactions: threaded comments and multi-type reactions.

Stage 2: Hybrid Fanout, Ephemeral Stories, and Live Chat
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Hybrid fan-out engine: push fanout for regular authors and pull-merge for high-follower hotkeys.
2. 24-hour ephemeral stories engine with HyperLogLog viewer counters and automated S3 expiration.
3. Distributed WebSocket cluster with Redis Pub/Sub for horizontal direct messaging.
4. Client presence heartbeat gateway (30-second ping with 60-second Redis TTL key).
5. Notification aggregator collapsing repeated interactions into batch digests.

Stage 3: Graph Recommendations, Search, and Ad Monetization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Adamic-Adar graph traversal algorithm computing mutual friend suggestions.
2. Elasticsearch / PostgreSQL full-text inverted index for `#hashtags` and user discovery.
3. Ad campaign manager supporting boosted posts, digital wallet escrows, and daily budget pacing.
4. Feed interleaving engine injecting 1 frequency-capped sponsored post per 5 organic items.
5. Content moderation filter checking uploaded text and images against abusive patterns.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a social network platform implementation, test these mission-critical operational behaviors:

1. **Celebrity Fanout Thundering Herd Prevention**:
   Simulate an author with 100,000 followers publishing a post. Verify that the fanout dispatcher
   does not flood the Redis cluster with 100,000 concurrent write operations, but instead stores
   the item in the author's key and delegates distribution to read-time merging.
2. **Concurrent Friendship Request Race Condition**:
   Simulate User :math:`A` requesting friendship with User :math:`B` at the exact same millisecond
   that User :math:`B` sends a friend request to User :math:`A`. The database uniqueness constraint
   on `(requester_id, addressee_id)` and ordered locking must prevent creating duplicate reciprocal
   records, cleanly transitioning the relationship to ``ACCEPTED``.
3. **Ghost Presence Cleanup on Abrupt Disconnection**:
   Simulate a mobile client abruptly dropping connection (e.g., entering an underground tunnel)
   without sending a clean WebSocket close frame. Verify that the client's online green dot
   clears within 60 seconds once the Redis TTL expires.
4. **Strict Ephemeral Story Access Boundary**:
   Verify that requesting a story URL after its 24-hour expiration timestamp returns ``404 Not Found``
   or ``410 Gone``, and that media files are marked for asynchronous deletion from object storage.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`chat_rooms_portal`: Real-time WebSockets, room multiplexing, and voice clips.
- :doc:`live_support_chat_system`: Live visitor chat, presence tracking, and agent assignment.
- :doc:`job_portal_platform`: Professional networking, applicant tracking, and recruitment pipelines.
- :doc:`../backend/rest_api_design_patterns`: REST standards, cursor pagination, and idempotency keys.
- :doc:`../devops/security`: Role-based access control, data privacy, and media security.

