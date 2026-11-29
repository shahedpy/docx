.. _bus-ticket-booking-platform:

Bus Ticket Booking Platform: Intercity Fleet and Seat Reservation System
========================================================================

.. figure:: assets/bus-ticket-booking-platform-architecture.svg
   :alt: Architectural diagram of an intercity bus booking platform illustrating route segment availability locking, interactive 2D seat matrices, real-time Redis hold locks, GPS fleet tracking, and conductor QR validation.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise bus booking platform coordinates segment-based route availability across intermediate stops, interactive lower/upper deck sleeper and seater matrices, 10-minute Redis locks with WebSocket synchronization, and conductor QR boarding verification.

Overview
--------

An intercity bus ticket booking platform (modeled after industry platforms such as redBus, FlixBus,
and Greyhound) manages complex multi-hop transit logistics, multi-operator fleet catalogs, dynamic seat
selection matrices, and time-critical reservation lifecycles. Unlike an airline booking system with
point-to-point flights or a cinema system with single-auditorium seat maps, an intercity coach service
operates on a continuous, multi-stop route graph: a single bus traveling from Station A to Station D makes
intermediate scheduled stops at B and C.

Building a production-ready bus transit reservation engine requires solving challenging distributed systems,
concurrency, and data modeling challenges:

- **Route Segment-Based Availability & Multi-Hop Seat Hopping**: A bus route is an ordered sequence of stops
  :math:`[S_0, S_1, S_2, \dots, S_n]`. A passenger traveling from :math:`S_0 \to S_1` occupies a seat only
  for that specific hop. The system must leave that exact seat available for another traveler booking
  from :math:`S_1 \to S_n`, maximizing coach yield without causing overlapping segment double-bookings.
- **Interactive 2D Deck Matrices (Lower & Upper Decks, Sleeper vs. Seater)**: Modern luxury coaches feature
  dual-deck configurations (Lower Deck with 2+1 or 2+2 executive semi-sleeper seats; Upper Deck with single
  and double sleeper berths). The frontend must render cabin geometries, driver cabin orientation, emergency
  exits, aisle pathways, berth orientations, and dynamic seat states (Available, Held, Booked, Female-Reserved).
- **10-Minute Ephemeral Seat Locks & Live WebSocket Sync**: During the checkout flow (passenger details entry,
  boarding/dropping point selection, payment processing), selected seats must be held exclusively for 10 minutes
  using distributed Redis locks (:code:`SET seat:lock:{trip_id}:{seat_id} {user_session_id} NX EX 600`).
  Active WebSocket connections broadcast seat state mutations to all active users viewing the same bus layout,
  immediately rendering contested seats as unavailable to eliminate stale booking attempts.
- **Gender-Adjacent Safety & Berth Allocation Policies**: To comply with transit safety standards, single female
  passengers booking sleeper berths or adjacent 2x2 seats trigger gender-locking rules: an adjacent empty berth
  or seat cannot be booked by a solo male traveler unless booked simultaneously under the same PNR.
- **Dynamic Boarding/Dropping Point Picklists**: Each route features multiple boarding landmarks (highway toll
  plazas, city terminals, metro interchanges) and dropping points, each with distinct pickup timetables,
  geo-coordinates, and local operator contact numbers.
- **Live GPS Fleet Telemetry & Transit Stop ETAs**: Onboard IoT GPS units stream location coordinates (latitude,
  longitude, speed, heading) every 15 seconds to a streaming ingestion pipeline (TimescaleDB / Redis Geo),
  computing dynamic arrival ETAs at downstream boarding stops.
- **M-Ticket Dispatch & Conductor Mobile QR Validation**: Instant ticket issuance via SMS, WhatsApp, and email
  delivers an encrypted M-Ticket with an offline-verifiable HMAC-SHA256 QR code for conductor mobile scanning
  in highway cellular dead zones.

This blueprint guides software engineers in building a resilient, high-concurrency bus booking marketplace
that balances high-read search caching with strict ACID segment-reservation guarantees.

Core System Architecture
------------------------

A production bus booking platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 24 38 38

   * - Domain Module
     - Primary Responsibilities
     - Key Technologies & Storage
   * - **Route & Schedule Graph Engine**
     - Manages multi-operator transit lines, sequenced boarding/dropping stops, stop-to-stop distances, estimated travel durations, and daily departure schedules.
     - PostgreSQL with PostGIS, Redis multi-hop route graph cache, pg_routing.
   * - **Dynamic Seat & Deck Inventory Manager**
     - Models 2D cabin coordinate grids for single/double-decker buses, 2+1/2+2 seat configurations, sleeper berths, window/aisle flags, and segment bitmasks.
     - PostgreSQL JSONB layout schemas, React SVG Canvas, Canvas 2D matrix renderer.
   * - **Ephemeral Reservation & Lock Coordinator**
     - Manages 10-minute temporary seat holds during passenger checkout, enforces atomic lease acquisition, and broadcasts lock events via WebSockets.
     - Redis with Redlock/Lua atomic lease scripts, Socket.IO / WebSocket cluster.
   * - **Fare Engine & Payment Checkout**
     - Calculates segment-based ticket tariffs, dynamic surge pricing, operator commission splits, and handles idempotency-safe payment capture.
     - Stripe / Razorpay Webhooks, PostgreSQL double-entry transit ledger.
   * - **Telemetry & Live Bus Tracking Engine**
     - Ingests 15-second onboard GPS coordinates, calculates real-time road speeds, updates delay alerts, and computes downstream stop ETAs.
     - TimescaleDB / Redis Geo, Kafka / RabbitMQ ingestion stream, OpenStreetMap / OSRM.
   * - **Boarding & Conductor Operations**
     - Generates HMAC-SHA256 encrypted digital M-Tickets (SMS/WhatsApp/PDF) and equips bus conductors with offline-capable QR scanner apps.
     - Twilio / WhatsApp Business Cloud API, React Native / Flutter offline SQLite scanner.

Route Segment-Based Inventory and Hop-by-Hop Locking
----------------------------------------------------

The defining engineering characteristic of intercity bus reservation is **route segment availability**.
Unlike a flight where a seat is either booked or free for the entire flight number, a long-distance bus route
operates as a directed acyclic path of intermediate stops:

.. math::

   R = [S_0, S_1, S_2, S_3, \dots, S_n]

The total trip comprises :math:`n` contiguous directional segments:

.. math::

   \text{Segments}(R) = \{ (S_0 \to S_1), (S_1 \to S_2), \dots, (S_{n-1} \to S_n) \}

When a traveler searches for a ticket from Station :math:`S_a` to Station :math:`S_b` (where :math:`0 \le a < b \le n`),
the reservation engine must verify that the requested seat is unbooked across **all** intermediate segments:

.. math::

   \text{RequestedSpan}(a, b) = \bigcup_{k=a}^{b-1} (S_k \to S_{k+1})

Segment Bitmask Representation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For maximum performance under high search volume, each seat's availability across an :math:`n`-segment route
is modeled as an :math:`n`-bit integer bitmask (where bit :math:`k = 1` signifies booked, and :math:`0` signifies free):

- Consider a 4-stop route: **Dhaka** (:math:`S_0`) :math:`\to` **Cumilla** (:math:`S_1`) :math:`\to` **Feni** (:math:`S_2`) :math:`\to` **Chittagong** (:math:`S_3`).
- The route contains 3 contiguous segments: :math:`\text{Seg}_0 (S_0 \to S_1)`, :math:`\text{Seg}_1 (S_1 \to S_2)`, :math:`\text{Seg}_2 (S_2 \to S_3)`.
- If Seat 12 is already booked for Dhaka :math:`\to` Cumilla (:math:`\text{Seg}_0`), its segment bitmask is:

  .. code-block:: text

     Seat 12 Bitmask: 001 (Segment 0 occupied, Segments 1 & 2 free)

- When Passenger B searches for Cumilla :math:`\to` Chittagong (:math:`\text{Seg}_1` and :math:`\text{Seg}_2`), their required query mask is:

  .. code-block:: text

     Query Mask (Seg 1 to Seg 2): 110

- The availability check executes via a single bitwise AND operation:

  .. code-block:: text

     Collision Check: (SeatBitmask & QueryMask) == 0
                      (001 & 110) == 000 (Result: 0 -> NO COLLISION. SEAT IS AVAILABLE!)

- If Passenger B books Seat 12 for Cumilla :math:`\to` Chittagong, the seat's updated bitmask becomes:

  .. code-block:: text

     Updated SeatBitmask: (001 | 110) = 111 (Seat 12 is now fully booked across all segments)

This segment-hopping model allows the operator to sell Seat 12 twice on the same physical trip without overbooking,
dramatically increasing coach capacity utilization.

10-Minute Distributed Seat Lock Protocol and WebSocket Sync
-----------------------------------------------------------

When a user selects a seat on the interactive bus layout, the system must immediately prevent other users from
selecting that same seat while the user enters passenger names, chooses pickup points, and completes payment.

.. code-block:: text

   [ Passenger Browser A ]          [ API Server / Lock Service ]          [ Redis Cluster ]          [ WebSocket Room (trip_482) ]
              |                                   |                                |                                   |
              |-- Select Seat 14A --------------->|                                |                                   |
              |   (trip_482, Seg 0->2)            |-- SET seat:lock:482:14A:mask...|                                   |
              |                                   |   NX EX 600 (Atomic Lua) ----->|                                   |
              |                                   |<-- Lock Acquired OK -----------|                                   |
              |<-- 200 OK (Hold ID, 600s TTL) ----|                                |                                   |
              |                                   |-- Broadcast seat_locked ------>|---------------------------------->|
              |                                   |   {seat: "14A", state: "held"} |                                   |-- Emit to Browser B
              |                                   |                                |                                   |   (Turns Seat 14A Grey)
              |-- Submit Payment & Checkout ----->|                                |                                   |
              |                                   |-- Atomic SQL Transaction ----->| [ PostgreSQL ]                    |
              |                                   |   Insert Booking & Segments    | INSERT INTO booked_seats...       |
              |                                   |   DEL seat:lock:482:14A ------>| (Release Redis Hold)              |
              |<-- 201 Created (Confirmed Ticket)-|                                |                                   |
              |                                   |-- Broadcast seat_booked ------>|---------------------------------->|
              |                                   |   {seat: "14A", state: "sold"} |                                   |-- Emit to Browser B
              |                                   |                                |                                   |   (Turns Seat 14A Red)

Atomic Lock Acquisition with Lua
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because a booking spans one or more route segments, a Redis lock must verify that none of the requested segments
are currently held by another user. This is enforced with an atomic Redis Lua script:

.. code-block:: lua

   -- KEYS[1]: Redis Key 'trip:{trip_id}:seat:{seat_id}:locks'
   -- ARGV[1]: User Session ID
   -- ARGV[2]: Requested Segment Mask (e.g. 3 for Seg 0+1)
   -- ARGV[3]: Lock TTL in seconds (e.g. 600)

   local current_mask = redis.call('GET', KEYS[1])
   if current_mask then
       local current_int = tonumber(current_mask)
       local requested_int = tonumber(ARGV[2])
       if (bit.band(current_int, requested_int) ~= 0) then
           return {0, "SEAT_SEGMENT_ALREADY_HELD"}
       end
       local new_mask = bit.bor(current_int, requested_int)
       redis.call('SET', KEYS[1], tostring(new_mask), 'EX', ARGV[3])
   else
       redis.call('SET', KEYS[1], ARGV[2], 'EX', ARGV[3])
   end

   -- Record the holding user for this segment span
   redis.call('SET', 'hold:' .. KEYS[1] .. ':' .. ARGV[1], ARGV[2], 'EX', ARGV[3])
   return {1, "LOCK_ACQUIRED"}

If the payment gateway does not return a successful capture within 600 seconds (10 minutes), the Redis key expires
automatically without requiring database rollbacks, immediately returning the seat to the available pool.

Interactive Deck Matrices, Seater vs. Sleeper Berths, and Gender Policies
-------------------------------------------------------------------------

Modern intercity bus operators deploy varied cabin layouts depending on trip distance and route terrain:

Deck Configuration Models
~~~~~~~~~~~~~~~~~~~~~~~~~

- **Single Deck Executive Seater (2+2 or 2+1)**:
  Features 36 to 45 pushback reclining seats with standard aisle spacing, left-side pairs (L1, L2), right-side
  pairs (R1, R2), and a rear 5-seater lounge bench.
- **Double Deck Sleeper / Semi-Sleeper Coach**:

  - **Lower Deck (Deck 1)**: Often configured with 2+1 semi-sleeper ergonomic calf-rest seats or private single sleeper berths.
  - **Upper Deck (Deck 2)**: Configured with 1+2 double-tier longitudinal sleeper berths (e.g., Berth U1 to U18) equipped
    with privacy curtains, individual reading lamps, charging sockets, and personal AC louvers.

Cabin Layout JSON Schema
~~~~~~~~~~~~~~~~~~~~~~~~

The database stores each bus's interior blueprint as a normalized 2D coordinate grid:

.. code-block:: json

   {
     "decks": [
       {
         "deck_number": 1,
         "deck_name": "Lower Deck",
         "rows": 10,
         "columns": 5,
         "driver_position": "front-right",
         "seats": [
           { "id": "L1", "row": 1, "col": 1, "type": "seater", "class": "semi-sleeper", "berth": null, "is_window": true },
           { "id": "L2", "row": 1, "col": 2, "type": "seater", "class": "semi-sleeper", "berth": null, "is_window": false },
           { "id": "AISLE", "row": 1, "col": 3, "type": "aisle" },
           { "id": "R1", "row": 1, "col": 4, "type": "seater", "class": "semi-sleeper", "berth": null, "is_window": false },
           { "id": "R2", "row": 1, "col": 5, "type": "seater", "class": "semi-sleeper", "berth": null, "is_window": true }
         ]
       },
       {
         "deck_number": 2,
         "deck_name": "Upper Deck",
         "rows": 6,
         "columns": 4,
         "seats": [
           { "id": "UB1", "row": 1, "col": 1, "type": "sleeper", "class": "single-berth", "length_units": 2, "is_window": true },
           { "id": "AISLE", "row": 1, "col": 2, "type": "aisle" },
           { "id": "UB2", "row": 1, "col": 3, "type": "sleeper", "class": "double-berth-inner", "length_units": 2, "is_window": false },
           { "id": "UB3", "row": 1, "col": 4, "type": "sleeper", "class": "double-berth-window", "length_units": 2, "is_window": true }
         ]
       }
     ]
   }

Gender-Adjacent Seat Allocation Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To enhance passenger security and privacy on overnight sleeper routes, bus reservation platforms enforce
gender-adjacent seat policies:

1. **Female-Adjacent Lock**: If a single female passenger books Seat :code:`UB2` (the inner berth of a double berth pair
   :code:`[UB2, UB3]`), the adjacent berth :code:`UB3` is immediately tagged as :code:`female_reserved`.
2. **Booking Validation**: If a subsequent male passenger attempts to select :code:`UB3`, the server validation
   blocks the selection with error code :code:`GENDER_SEAT_POLICY_VIOLATION: Seat adjacent to female traveler`.
3. **Exceptions**: A male traveler may only book :code:`UB3` if both :code:`UB2` and :code:`UB3` are purchased together
   in the same checkout transaction (e.g. couples, families, or group bookings).
4. **Auto-Release Policy**: If the female passenger cancels her booking prior to departure, the adjacent seat's
   gender restriction tag is cleared and becomes open to all passengers.

Domain Data Model
-----------------

The database architecture models operators, bus coach templates, multi-stop routes, scheduled trips,
segment-level reservations, passenger tickets, and conductor check-ins:

.. code-block:: sql

   -- 1. Bus Operators (Fleet Owners)
   CREATE TABLE bus_operators (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       legal_name VARCHAR(120) NOT NULL,
       brand_name VARCHAR(80) NOT NULL,
       contact_email VARCHAR(120) NOT NULL UNIQUE,
       helpline_number VARCHAR(30) NOT NULL,
       rating_score NUMERIC(3, 2) DEFAULT 5.00,
       is_verified BOOLEAN DEFAULT TRUE,
       created_at TIMESTAMPTZ DEFAULT NOW()
   );

   -- 2. Physical Buses & Layout Classes
   CREATE TABLE buses (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       operator_id UUID NOT NULL REFERENCES bus_operators(id) ON DELETE CASCADE,
       registration_number VARCHAR(40) NOT NULL UNIQUE,
       coach_type VARCHAR(50) NOT NULL, -- 'AC Sleeper 2+1', 'Volvo Multi-Axle Semi-Sleeper', 'Standard Seater'
       total_decks INT DEFAULT 1 CHECK (total_decks IN (1, 2)),
       total_seats INT NOT NULL,
       has_wifi BOOLEAN DEFAULT FALSE,
       has_usb_charging BOOLEAN DEFAULT TRUE,
       has_live_tracking BOOLEAN DEFAULT TRUE,
       layout_schema JSONB NOT NULL, -- Full 2D coordinate grid definitions
       created_at TIMESTAMPTZ DEFAULT NOW()
   );

   -- 3. Individual Seats / Berths
   CREATE TABLE bus_seats (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       bus_id UUID NOT NULL REFERENCES buses(id) ON DELETE CASCADE,
       seat_number VARCHAR(10) NOT NULL, -- '14', 'UB1', 'L3'
       deck_number INT DEFAULT 1,
       row_index INT NOT NULL,
       column_index INT NOT NULL,
       seat_type VARCHAR(20) NOT NULL, -- 'seater', 'sleeper'
       berth_tier VARCHAR(20) DEFAULT NULL, -- 'lower', 'upper'
       is_window BOOLEAN DEFAULT FALSE,
       paired_adjacent_seat_id UUID REFERENCES bus_seats(id), -- For gender-adjacent checking
       created_at TIMESTAMPTZ DEFAULT NOW(),
       UNIQUE (bus_id, seat_number)
   );

   -- 4. Routes and Sequenced Stops
   CREATE TABLE routes (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       operator_id UUID NOT NULL REFERENCES bus_operators(id),
       route_name VARCHAR(120) NOT NULL, -- 'Dhaka - Chittagong Express'
       origin_city VARCHAR(80) NOT NULL,
       destination_city VARCHAR(80) NOT NULL,
       total_distance_km NUMERIC(6, 2) NOT NULL,
       estimated_duration_minutes INT NOT NULL,
       is_active BOOLEAN DEFAULT TRUE
   );

   CREATE TABLE route_stops (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       route_id UUID NOT NULL REFERENCES routes(id) ON DELETE CASCADE,
       stop_sequence INT NOT NULL, -- 0 for origin, 1 for stop B, 2 for stop C, n for destination
       stop_name VARCHAR(100) NOT NULL, -- 'Sayedabad Central Bus Terminal'
       city VARCHAR(80) NOT NULL,
       latitude NUMERIC(10, 7) NOT NULL,
       longitude NUMERIC(10, 7) NOT NULL,
       landmark_description TEXT,
       is_boarding_point BOOLEAN DEFAULT TRUE,
       is_dropping_point BOOLEAN DEFAULT TRUE,
       minutes_from_origin INT NOT NULL,
       UNIQUE (route_id, stop_sequence)
   );

   -- 5. Scheduled Trips (Instances of a Route on a Specific Date)
   CREATE TABLE bus_trips (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       route_id UUID NOT NULL REFERENCES routes(id),
       bus_id UUID NOT NULL REFERENCES buses(id),
       departure_time TIMESTAMPTZ NOT NULL,
       estimated_arrival_time TIMESTAMPTZ NOT NULL,
       base_fare_subunit INT NOT NULL, -- e.g. 120000 = $120.00
       trip_status VARCHAR(30) DEFAULT 'SCHEDULED', -- 'SCHEDULED', 'BOARDING', 'ON_ROUTE', 'COMPLETED', 'CANCELLED'
       gps_device_imei VARCHAR(50) DEFAULT NULL,
       created_at TIMESTAMPTZ DEFAULT NOW()
   );

   -- 6. Passenger Bookings (Orders)
   CREATE TABLE bookings (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       pnr_number VARCHAR(16) NOT NULL UNIQUE, -- 'RED-84920482'
       trip_id UUID NOT NULL REFERENCES bus_trips(id),
       user_id UUID DEFAULT NULL, -- Nullable for guest checkouts
       boarding_stop_id UUID NOT NULL REFERENCES route_stops(id),
       dropping_stop_id UUID NOT NULL REFERENCES route_stops(id),
       primary_contact_name VARCHAR(100) NOT NULL,
       primary_contact_phone VARCHAR(30) NOT NULL,
       primary_contact_email VARCHAR(120) NOT NULL,
       total_amount_subunit INT NOT NULL,
       booking_status VARCHAR(30) DEFAULT 'CONFIRMED', -- 'PENDING', 'CONFIRMED', 'CANCELLED', 'REFUNDED'
       payment_gateway_ref VARCHAR(100),
       created_at TIMESTAMPTZ DEFAULT NOW()
   );

   -- 7. Individual Booked Seats and Passenger Profiles
   CREATE TABLE booked_seats (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       booking_id UUID NOT NULL REFERENCES bookings(id) ON DELETE CASCADE,
       trip_id UUID NOT NULL REFERENCES bus_trips(id),
       seat_id UUID NOT NULL REFERENCES bus_seats(id),
       passenger_name VARCHAR(100) NOT NULL,
       passenger_gender VARCHAR(10) NOT NULL CHECK (passenger_gender IN ('MALE', 'FEMALE', 'OTHER')),
       passenger_age INT NOT NULL,
       fare_subunit INT NOT NULL,
       boarding_status VARCHAR(20) DEFAULT 'NOT_BOARDED', -- 'NOT_BOARDED', 'BOARDED', 'NO_SHOW'
       boarded_at TIMESTAMPTZ DEFAULT NULL
   );

   -- 8. Segment Occupancy Ledger (ACID Bitmask / Segment Mapping)
   CREATE TABLE trip_segment_reservations (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       trip_id UUID NOT NULL REFERENCES bus_trips(id),
       seat_id UUID NOT NULL REFERENCES bus_seats(id),
       from_stop_sequence INT NOT NULL,
       to_stop_sequence INT NOT NULL,
       booking_id UUID NOT NULL REFERENCES bookings(id) ON DELETE CASCADE,
       booked_gender VARCHAR(10) NOT NULL,
       created_at TIMESTAMPTZ DEFAULT NOW(),
       -- Constraint ensuring no segment overlap for the same seat on the same trip
       EXCLUDE USING gist (
           trip_id WITH =,
           seat_id WITH =,
           int4range(from_stop_sequence, to_stop_sequence) WITH &&
       )
   );

   -- 9. Conductor Verification Audit Log
   CREATE TABLE conductor_checkin_logs (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       booking_id UUID NOT NULL REFERENCES bookings(id),
       seat_id UUID NOT NULL REFERENCES bus_seats(id),
       conductor_user_id UUID NOT NULL,
       stop_id UUID NOT NULL REFERENCES route_stops(id),
       scan_timestamp TIMESTAMPTZ DEFAULT NOW(),
       verification_method VARCHAR(30) DEFAULT 'QR_SCAN', -- 'QR_SCAN', 'MANUAL_PHONE', 'OFFLINE_SYNC'
       is_valid BOOLEAN NOT NULL,
       sync_latency_ms INT DEFAULT 0
   );

   CREATE INDEX idx_trips_search ON bus_trips (route_id, departure_time);
   CREATE INDEX idx_segment_reservations ON trip_segment_reservations (trip_id, seat_id);

Core REST API Endpoints
-----------------------

A production bus booking platform exposes clean, idempotent endpoints for search, seating, locks,
checkout, GPS tracking, and conductor validation:

.. list-table:: Core REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Path
     - Description & Query Parameters
   * - ``GET``
     - ``/api/v1/search/buses``
     - Search available bus trips by ``from_city``, ``to_city``, and ``departure_date``. Returns operator cards, departure/arrival times, fare ranges, and free seat counts.
   * - ``GET``
     - ``/api/v1/trips/{trip_id}/layout``
     - Retrieves the 2D seat matrix for the specified trip, populated with real-time seat availability and gender restriction tags for the requested boarding/dropping segment.
   * - ``POST``
     - ``/api/v1/trips/{trip_id}/seats/lock``
     - Acquires a 10-minute temporary Redis hold on selected seats for the requested route segment span. Returns a ``hold_token`` and countdown timestamp.
   * - ``DELETE``
     - ``/api/v1/trips/{trip_id}/seats/lock``
     - Releases an active seat hold immediately if the passenger cancels seat selection or navigates back.
   * - ``POST``
     - ``/api/v1/bookings/checkout``
     - Validates passenger details and gender policies, verifies active ``hold_token``, creates a pending order, and returns a payment gateway checkout intent.
   * - ``POST``
     - ``/api/v1/webhooks/payment``
     - Webhook endpoint for payment gateway capture. Atomically commits the booking in PostgreSQL, releases Redis locks, and dispatches M-Tickets.
   * - ``GET``
     - ``/api/v1/trips/{trip_id}/live-tracking``
     - Returns the real-time GPS coordinate stream, instantaneous road speed, and computed downstream stop arrival ETAs for the active trip.
   * - ``POST``
     - ``/api/v1/conductor/validate-ticket``
     - Validates a passenger's scanned QR code against the trip manifest. Supports offline signature verification and asynchronous check-in sync.

Implementation Stages
---------------------

A robust implementation progresses across three developmental stages:

Stage 1: Multi-Hop Route Engine, Deck Matrices, and Search
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Implement PostgreSQL schema with `bus_operators`, `buses`, `routes`, `route_stops`, and `bus_trips`.
2. Configure GiST range exclusion constraints (`int4range`) preventing overlapping segment double-bookings.
3. Build the 2D interactive canvas renderer displaying Lower and Upper deck seating layouts with aisle spacing.
4. Implement route stop graph search returning all trips connecting requested origin and destination stops.

Stage 2: 10-Minute Distributed Holds, WebSockets, and Payment Gateway
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Implement Redis atomic Lua scripts for 10-minute seat lock acquisition across contiguous segment bitmasks.
2. Integrate WebSocket rooms for active trips, broadcasting seat state updates (`held`, `sold`, `released`) in real-time.
3. Enforce gender-adjacent booking policies preventing solo male reservations on female-adjacent sleeper berths.
4. Integrate Stripe / Razorpay checkout with webhook handlers committing bookings and updating segment bitmasks.
5. Implement background BullMQ worker releasing expired Redis holds and emitting unlock broadcasts.

Stage 3: Live GPS Telemetry, Conductor Offline QR Scanner, and Dynamic Pricing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Build high-throughput IoT GPS ingestion endpoint receiving 15-second bus coordinate telemetry.
2. Calculate live downstream stop arrival ETAs using road speed averages and open-source routing (OSRM).
3. Generate M-Tickets with HMAC-SHA256 encrypted QR codes dispatched via SMS and WhatsApp.
4. Develop offline-first React Native / Flutter conductor scanning app with SQLite local manifest sync.
5. Implement dynamic pricing engine adjusting seat tariffs based on departure countdown and remaining segment load factor.

.. _ticket-inventory-claim-options:

Choosing a ticket inventory claim
---------------------------------

A listing can show one ticket left to two buyers at the same time. Treat that
quantity as a snapshot. A checkout acquires inventory only when a write
succeeds under the same concurrency rules used by every other checkout.

.. list-table:: Claim strategies by inventory shape
   :header-rows: 1
   :class: wrapped-table

   * - Inventory shape
     - Strategy
     - Result to check
   * - One remaining quantity per event
     - Decrement only in an update whose condition requires positive stock.
     - No returned row means the request did not acquire stock.
   * - Several related rows must agree
     - Lock the rows in a consistent order and recheck the rules inside a
       short transaction.
     - Roll back when any rule fails. Begin external payment after the hold commits.
   * - Collisions are uncommon
     - Compare the record version as part of the conditional update.
     - Re-read on conflict and bound retries. Stop if the ticket is already gone.
   * - An assigned seat spans several route segments
     - Claim the overlapping segments as one hold and enforce the booking
       invariant in the durable store.
     - Competing buyers cannot acquire the same seat for overlapping segments.

For unassigned tickets, a PostgreSQL claim on a single inventory row can be
expressed as follows.

.. code-block:: postgresql

   UPDATE event_inventory
   SET remaining = remaining - 1
   WHERE event_id = $1 AND remaining > 0
   RETURNING remaining;

Use this claim to begin a reservation, with durable ownership and expiry
recorded in the same transaction. The payment request can use the reservation
ID as the idempotency key for that payment operation. Confirmation verifies
ownership and applies the effect of each provider event at most once. An
expiry worker releases inventory only when the expired reservation still owns
it. This prevents an old timer from clearing a newer hold.

For a sale rehearsal, start with one ticket and submit many requests at once.
Check that at most one active hold or sale exists for it, losing requests never
initiate a charge, and stock never becomes negative. Replay the same checkout
and payment callback, then exercise expiry followed by a late callback. Check
the final inventory and payment records together.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a bus booking platform implementation, test these mission-critical operational behaviors:

1. **Overlapping Segment Multi-Hop Race Collision**:
   Simulate two travelers simultaneously attempting to book Seat 14 on a route Dhaka :math:`\to` Cumilla :math:`\to`
   Feni :math:`\to` Chittagong. Traveler A selects Dhaka :math:`\to` Feni (Segments 0 and 1), while Traveler B selects
   Cumilla :math:`\to` Chittagong (Segments 1 and 2). Because Segment 1 overlaps, the atomic Redis Lua lock and PostgreSQL
   GiST range exclusion must grant the seat to whichever request arrives first (down to the microsecond) and reject
   the second with an explicit ``SEGMENT_COLLISION`` error.

2. **Expired 10-Minute Hold with In-Flight 3D-Secure Payment Webhook**:
   Simulate a passenger whose bank OTP authentication takes 10 minutes and 15 seconds, causing the payment gateway webhook
   to arrive right as the Redis 10-minute hold expires. The webhook receiver must verify whether the seat was claimed
   by another user in the 15-second gap:
   
   - If the seat is still free, the webhook handler atomically re-acquires the lock and confirms the ticket.
   - If another passenger locked or booked the seat, the handler automatically triggers a 100% gateway refund, logs
     the event, and sends an immediate SMS notification prompting the passenger to select an alternative seat.

3. **Gender-Adjacent Rule Violation Prevention**:
   Verify that when a solo female traveler holds Upper Berth 4 (a double berth pair with Berth 5), any concurrent or
   subsequent request by a male passenger to select Berth 5 is rejected by both frontend validation and backend API
   policy filters. Verify that if the female passenger releases her hold, Berth 5 immediately re-opens to male travelers.

4. **Conductor Offline Highway QR Verification with Anti-Double-Boarding Sync**:
   Simulate a bus conductor scanning passenger QR tickets in a remote highway stretch with zero cellular connectivity.
   The mobile scanner must verify the offline cryptographic HMAC signature embedded in the QR payload using a locally cached
   operator public key. When network connectivity restores at the next terminal, the scanner must upload its local SQLite
   check-in log, reconciling timestamps with any online cancellations to prevent double-boarding fraud.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog organized by technical complexity.
- :doc:`tour_and_travel_platform`: Multi-service OTA platform, dynamic holiday bundling, and hotel room grids.
- :doc:`restaurant_pos_system`: Interactive floor plan table reservation and kitchen order display.
- :doc:`digital_wallet_payment_platform`: Double-entry accounting ledgers, payment webhooks, and idempotent checkouts.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, cryptographic signatures, and payment data protection.
