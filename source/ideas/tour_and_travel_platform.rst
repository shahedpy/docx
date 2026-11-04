.. _tour-and-travel-platform:

Tour and Travel Booking Platform: Multi-Service OTA and Vacation Packages
=========================================================================

.. figure:: assets/tour-and-travel-platform-architecture.svg
   :alt: Architectural diagram of an online travel agency (OTA) platform illustrating federated inventory search, two-phase date-range booking locks, dynamic vacation packaging, and supplier extranet management.
   :align: center
   :width: 100%
   :class: topic-infographic

   An enterprise Online Travel Agency (OTA) platform coordinates federated inventory search across hotels, flights, and tours, two-phase date-range booking locks, dynamic vacation packaging, and supplier extranets.

Overview
--------

An Online Travel Agency (OTA) and Tour & Travel Booking Platform coordinates the high-volume,
multi-product vacation booking ecosystem—aggregating hotel rooms, scheduled group tours, flight
itineraries, and car rentals into a seamless digital consumer marketplace. While a standalone
hotel reservation engine manages a single property, an enterprise OTA coordinates federated
search across thousands of independent hoteliers, global distribution systems (GDS), tour operators,
and activity providers with real-time price volatility and multi-currency settlement.

Building a production-ready travel marketplace requires solving complex distributed systems,
concurrency, and data modeling challenges:

- **Federated Multi-Inventory Search**: Fan-out querying across independent inventory sources
  (hotel room grids, flight seat classes, guided tour departure schedules, rental vehicles),
  reconciling disparate availability models into sub-50ms consumer search responses.
- **Two-Phase Date-Range Inventory Locks**: Preventing catastrophic overbooking across continuous
  date intervals (:math:`[T_{\text{check-in}}, T_{\text{check-out}}]`) by acquiring a temporary
  15-minute soft lock during checkout and atomically committing the reservation upon verified
  payment gateway capture.
- **Dynamic Vacation Package Bundling**: Combining hotel accommodations, flight legs, day-by-day
  guided excursions, and airport transfers into bundled vacation packages with automated margin
  calculations, child rate tiers, and promotional discount codes.
- **Multi-Currency FX Engine**: Displaying live localized pricing across dozens of currencies
  (USD, EUR, GBP, AUD, SGD) with automated daily foreign exchange rate ingestion and currency
  volatility buffers.
- **Supplier Extranet Portal**: Equipping independent hoteliers and tour operators with secure
  portals to manage their room allotments, set seasonal peak rates, define blackout dates, and
  confirm guest arrivals.
- **Voucher Generation and QR Check-in**: Compiling tamper-proof digital travel vouchers and
  boarding e-tickets with cryptographic QR codes for offline check-in validation at hotel desks
  and tour departure points.

This blueprint guides software engineers in building a resilient, high-concurrency travel
booking engine that balances high-read search caching with strict ACID transactional guarantees.

Core System Architecture
------------------------

A production travel platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **Federated Search Engine**
     - Execute multi-product availability searches, manage Redis price grid caches, and geocode
       destination cities and landmarks.
     - ``SearchQuery``, ``DestinationCity``, ``PriceGridCache``, ``InventoryAggregator``
   * - **Hotel & Room Inventory**
     - Manage hotel profiles, room types, bed configurations, daily allotments, seasonal rate
       tiers, and blackout periods.
     - ``Hotel``, ``RoomType``, ``DailyAvailability``, ``RatePlan``, ``RoomAmenity``
   * - **Tours & Itineraries**
     - Define multi-day vacation packages, day-by-day itineraries, meal inclusions, group
       departure dates, and tour guide assignments.
     - ``TourPackage``, ``ItineraryDay``, ``TourDeparture``, ``GuideAssignment``
   * - **Two-Phase Booking Lock**
     - Acquire 15-minute Redis inventory holds during checkout, manage expiration timers,
       and atomically transition to confirmed bookings.
     - ``BookingOrder``, ``BookingHoldLock``, ``PaymentSession``, ``OrderLineItem``
   * - **Package Bundler & FX**
     - Bundle disparate travel components into unified packages, compute package margins,
       and convert currencies with buffer spreads.
     - ``VacationPackage``, ``BundlePricingRule``, ``CurrencyRate``, ``DiscountRule``
   * - **Supplier Extranet**
     - Provide hoteliers and tour operators with allocation calendars, booking notifications,
       and post-trip commission payout ledgers.
     - ``SupplierAccount``, ``ContractAllotment``, ``CommissionRule``, ``PayoutBatch``

Federated Search and Price Grid Matrix Caching
----------------------------------------------

Travel consumers expect instant search filtering across dates and destinations. Directly querying
thousands of relational availability rows on every keystroke causes database exhaustion:

- **2D Date-by-Room Matrix Caching**:
  For every hotel, room inventory and rates are pre-aggregated into Redis hashes segmented
  by month:

  .. code-block:: text

     HGET hotel:grid:{hotel_id}:{year_month} {YYYY-MM-DD}:{room_type_id}
     Returns: {"available": 4, "rate": 150.00, "currency": "USD", "min_stay": 1}

- **Search Fan-out and Sub-50ms Response**:
  When a user searches for *"Dubai, Nov 2 - Nov 6 (4 nights), 2 Adults"*, the search service:
  1. Resolves destination city coordinates via Elasticsearch;
  2. Queries the Redis price grids of candidate hotels in parallel using pipelined commands;
  3. Evaluates minimum stay restrictions and maximum room occupancy rules;
  4. Returns sorted, aggregated results in under 50ms without hitting the primary database.
- **Cache Invalidation on Supplier Updates**:
  When a hotelier updates rates or reduces room allotments in the extranet, a background worker
  updates the PostgreSQL master record and surgically updates the corresponding Redis hash fields
  before publishing a cache invalidation event.

Two-Phase Date-Range Booking Lock Protocol
------------------------------------------

The greatest operational risk in online booking is the **double-booking collision**, where two
travelers attempt to book the final available room for the same dates simultaneously:

.. list-table:: Two-Phase Reservation Protocol
   :header-rows: 1
   :widths: 20 40 40

   * - Phase
     - Operational Trigger
     - System Actions & Concurrency Safeguards
   * - **Phase 1: Soft Lock**
       *(Temporary Hold)*
     - Traveler clicks *"Reserve"* and proceeds to checkout form.
     - The system acquires a distributed Redis lock with a strict 15-minute TTL:

       .. code-block:: text

          SET lock:room:{room_type_id}:{date} {booking_id} NX EX 900

       Decrements temporary available allotment in Redis. The inventory is held exclusively
       while the traveler enters card details.
   * - **Phase 2: Hard Commit**
       *(Payment Capture)*
     - Payment gateway webhook fires with verified charge receipt.
     - The application executes an atomic database transaction:
       - Transitions booking status from ``HELD`` to ``CONFIRMED``;
       - Permanently increments `booked_rooms` in PostgreSQL;
       - Releases the Redis lock key and generates the official PDF booking voucher.
   * - **Timeout Expiration**
       *(Auto-Release)*
     - Traveler abandons cart or payment fails within 15 minutes.
     - The Redis key expires automatically via native TTL; a BullMQ cleanup job marks the
       booking order as ``EXPIRED`` and restores available room capacity.

Dynamic Vacation Package Bundling
---------------------------------

Unlike single-product bookings, vacation packages bundle multiple travel components into a
single cohesive itinerary:

.. math::

   \text{Package Price} = \sum (\text{Hotel Nights} \times \text{Room Rate}) + \sum \text{Flight Fares} + \sum \text{Tour Seats} + \text{Package Margin}

Where:

- **Hotel Component**: Prorated accommodation costs based on room tier and occupancy.
- **Tour Component**: Fixed excursion rates per adult and discounted child rates.
- **Flight Component**: Aggregated fares fetched from GDS airline APIs.
- **Package Margin**: Configured markup (e.g., 12% gross margin) minus bundle promotional discounts
  (e.g., $50 discount applied when booking Hotel + Tour together).

Interactive Day-by-Day Itineraries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Tour packages include structured daily schedules:

- **Day 1**: Airport pickup, private car transfer to hotel, evening welcome dinner.
- **Day 2**: Full-day guided city sightseeing tour (Breakfast included, licensed local guide).
- **Day 3**: Free leisure day or optional desert safari excursion.
- **Day 4**: Hotel check-out, souvenir shopping, airport departure transfer.

Each itinerary milestone stores geocoded map coordinates, meal inclusion flags, and emergency
supplier contact numbers, which are automatically rendered in the traveler's offline mobile voucher.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the travel and tour booking domain:

.. code-block:: sql

   -- Suppliers and Hoteliers (Extranet Partners)
   CREATE TABLE suppliers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       company_name VARCHAR(150) NOT NULL,
       supplier_type VARCHAR(30) NOT NULL CHECK (supplier_type IN ('HOTELIER', 'TOUR_OPERATOR', 'CAR_RENTAL', 'AIRLINE')),
       email VARCHAR(255) NOT NULL UNIQUE,
       phone VARCHAR(40),
       commission_rate NUMERIC(5, 2) NOT NULL DEFAULT 15.00, -- 15% OTA commission
       payout_bank_details JSONB,
       is_verified BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Hotels and Accommodation Properties
   CREATE TABLE hotels (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       supplier_id UUID NOT NULL REFERENCES suppliers(id) ON DELETE RESTRICT,
       name VARCHAR(150) NOT NULL,
       star_rating INT NOT NULL CHECK (star_rating BETWEEN 1 AND 5),
       city VARCHAR(80) NOT NULL,
       country VARCHAR(60) NOT NULL,
       address TEXT NOT NULL,
       latitude NUMERIC(9, 6),
       longitude NUMERIC(9, 6),
       check_in_time TIME NOT NULL DEFAULT '14:00:00',
       check_out_time TIME NOT NULL DEFAULT '11:00:00',
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE INDEX idx_hotels_city ON hotels(city, star_rating);

   -- Hotel Room Types
   CREATE TABLE room_types (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       hotel_id UUID NOT NULL REFERENCES hotels(id) ON DELETE CASCADE,
       name VARCHAR(100) NOT NULL, -- e.g. Deluxe Ocean View Suite
       max_adults INT NOT NULL DEFAULT 2,
       max_children INT NOT NULL DEFAULT 1,
       base_price_per_night NUMERIC(10, 2) NOT NULL,
       total_inventory_rooms INT NOT NULL,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Daily Room Availability and Pricing Grid
   CREATE TABLE room_daily_availability (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       room_type_id UUID NOT NULL REFERENCES room_types(id) ON DELETE CASCADE,
       calendar_date DATE NOT NULL,
       price_per_night NUMERIC(10, 2) NOT NULL,
       total_rooms INT NOT NULL,
       booked_rooms INT NOT NULL DEFAULT 0,
       is_blackout BOOLEAN NOT NULL DEFAULT FALSE,
       CONSTRAINT unique_room_date UNIQUE (room_type_id, calendar_date),
       CONSTRAINT valid_capacity CHECK (booked_rooms <= total_rooms)
   );

   CREATE INDEX idx_room_avail_search ON room_daily_availability(room_type_id, calendar_date, is_blackout);

   -- Guided Tour Packages
   CREATE TABLE tour_packages (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       supplier_id UUID NOT NULL REFERENCES suppliers(id) ON DELETE RESTRICT,
       title VARCHAR(200) NOT NULL, -- e.g. 5-Day Tropical Bali & Ubud Highlights
       destination_city VARCHAR(80) NOT NULL,
       duration_days INT NOT NULL,
       duration_nights INT NOT NULL,
       base_price_adult NUMERIC(10, 2) NOT NULL,
       base_price_child NUMERIC(10, 2) NOT NULL,
       overview TEXT NOT NULL,
       is_active BOOLEAN NOT NULL DEFAULT TRUE,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Day-by-Day Tour Itinerary Milestones
   CREATE TABLE itinerary_days (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       tour_package_id UUID NOT NULL REFERENCES tour_packages(id) ON DELETE CASCADE,
       day_number INT NOT NULL,
       title VARCHAR(150) NOT NULL,
       description TEXT NOT NULL,
       meal_inclusions VARCHAR(50) DEFAULT 'Breakfast', -- Breakfast, Lunch, Dinner
       accommodation_note VARCHAR(150),
       CONSTRAINT unique_tour_day UNIQUE (tour_package_id, day_number)
   );

   -- Group Tour Departure Schedules
   CREATE TABLE tour_departures (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       tour_package_id UUID NOT NULL REFERENCES tour_packages(id) ON DELETE CASCADE,
       departure_date DATE NOT NULL,
       return_date DATE NOT NULL,
       max_group_capacity INT NOT NULL DEFAULT 20,
       booked_seats INT NOT NULL DEFAULT 0,
       status VARCHAR(20) NOT NULL DEFAULT 'AVAILABLE' CHECK (status IN ('AVAILABLE', 'SOLDOUT', 'CANCELLED')),
       CONSTRAINT valid_seats CHECK (booked_seats <= max_group_capacity)
   );

   -- Master Consumer Bookings
   CREATE TABLE bookings (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       booking_reference VARCHAR(30) NOT NULL UNIQUE, -- e.g. TRV-2024-88912
       traveler_user_id UUID NOT NULL,
       currency VARCHAR(3) NOT NULL DEFAULT 'USD',
       total_amount NUMERIC(12, 2) NOT NULL,
       status VARCHAR(20) NOT NULL DEFAULT 'HELD' CHECK (status IN ('HELD', 'CONFIRMED', 'CANCELLED', 'REFUNDED', 'EXPIRED')),
       hold_expires_at TIMESTAMPTZ NOT NULL DEFAULT (CURRENT_TIMESTAMP + INTERVAL '15 minutes'),
       payment_gateway_ref VARCHAR(100),
       confirmed_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Itemized Components of a Booking
   CREATE TABLE booking_items (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       booking_id UUID NOT NULL REFERENCES bookings(id) ON DELETE CASCADE,
       item_type VARCHAR(20) NOT NULL CHECK (item_type IN ('HOTEL', 'TOUR', 'FLIGHT', 'CAR')),
       reference_item_id UUID NOT NULL, -- room_type_id or tour_departure_id
       start_date DATE NOT NULL,
       end_date DATE NOT NULL,
       quantity INT NOT NULL DEFAULT 1,
       unit_price NUMERIC(10, 2) NOT NULL,
       total_price NUMERIC(10, 2) NOT NULL
   );

   -- Cryptographic Travel Vouchers (E-Tickets)
   CREATE TABLE travel_vouchers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       booking_id UUID NOT NULL REFERENCES bookings(id) ON DELETE CASCADE,
       voucher_code VARCHAR(50) NOT NULL UNIQUE,
       qr_token VARCHAR(128) NOT NULL UNIQUE,
       pdf_file_url TEXT NOT NULL,
       is_redeemed BOOLEAN NOT NULL DEFAULT FALSE,
       redeemed_at TIMESTAMPTZ,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

Core REST API Endpoints
-----------------------

A tour and travel booking backend exposes the following primary endpoints:

.. list-table:: Primary Travel OTA REST API Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/search/hotels``
     - Federated search querying cached price grids by destination, dates, and guests.
   * - ``GET``
     - ``/api/v1/search/tours``
     - Search vacation packages and day tours filtered by city, duration, and budget.
   * - ``POST``
     - ``/api/v1/bookings/initiate``
     - Acquire 15-minute temporary hold on rooms/seats with atomic Redis lock.
   * - ``POST``
     - ``/api/v1/bookings/checkout/pay``
     - Submit payment capture; webhook transitions booking to ``CONFIRMED``.
   * - ``GET``
     - ``/api/v1/bookings/{id}/voucher.pdf``
     - Generate and download official travel voucher with scannable QR verification code.
   * - ``GET``
     - ``/api/v1/extranet/allotments``
     - Supplier inspects and updates daily room rate and allotment calendar.
   * - ``POST``
     - ``/api/v1/extranet/vouchers/verify``
     - Supplier scans traveler QR code at hotel desk/tour gate to redeem voucher.
   * - ``GET``
     - ``/api/v1/packages/vacation-bundles``
     - Fetch curated multi-service packages with dynamic bundled discount pricing.

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Hotel & Tour Catalog, Search Engine, and Availability Grids
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Hotel and room type catalog management with photo gallery upload to S3/CDN.
2. Tour package builder with day-by-day itinerary milestones and meal inclusions.
3. Daily room availability and rate matrix schema with supplier update forms.
4. Federated search API querying cached availability grids with destination geocoding.
5. Consumer web and mobile responsive search interface with date-range pickers.

Stage 2: Two-Phase Booking Locks, Payment Capture, and Vouchers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. 15-minute temporary reservation lock engine using Redis distributed keys.
2. Checkout workflow with multi-currency payment gateway capture (Stripe/PayPal).
3. Two-phase commit logic transitioning held orders to confirmed database bookings.
4. Automated background BullMQ cleanup worker releasing expired unpaid holds.
5. Serverless PDF travel voucher generator compiling e-tickets with QR check-in codes.

Stage 3: Dynamic Package Bundling, Supplier Extranet, and Payouts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Dynamic package bundling engine combining hotel stays with guided tour departures.
2. Multi-currency foreign exchange converter with automated daily rate sync.
3. Supplier extranet portal for hoteliers and tour guides to manage rates and blackout dates.
4. Partner QR verification scanner app for on-site voucher check-in redemption.
5. Post-stay supplier payout and commission ledger calculating net disbursements.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a travel booking platform implementation, test these mission-critical operational behaviors:

1. **Date-Range Overlapping Room Collision**:
   Simulate two travelers simultaneously attempting to book the final available Deluxe Room in a
   hotel where Traveler A requests `[Nov 2 to Nov 5]` and Traveler B requests `[Nov 4 to Nov 7]`.
   Because November 4 overlaps, the booking service must enforce atomic locking across all
   encompassed dates in the interval, granting the reservation to Traveler A and alerting Traveler B
   of the unavailability.
2. **Payment Webhook Race Recovery (Late Capture)**:
   Simulate a traveler whose bank takes 15 minutes and 10 seconds to approve 3D-Secure card verification,
   causing the payment webhook to arrive right as the 15-minute hold expires. The webhook receiver
   must verify whether the inventory was subsequently re-booked by another traveler: if free, it
   re-acquires and confirms; if taken, it triggers an automated full refund with an apology notice.
3. **Multi-Currency FX Rounding Drift**:
   Verify that converting room rates from Japanese Yen (`JPY`) to British Pounds (`GBP`) and back
   does not accumulate fractional penny rounding discrepancies. Monetary amounts must be stored
   in standard integer cents/subunits and converted at fixed checkout snapshot rates.
4. **Supplier Rate Invalidation Cache Race**:
   Verify that when a hotelier updates a room rate from $80 to $120 in the extranet, cached Redis
   price grid entries are invalidated immediately, ensuring that subsequent search queries reflect
   the updated tariff without stale pricing discrepancies.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`restaurant_pos_system`: Table floor plans, modifiers, and dining reservations.
- :doc:`clinic_management_system`: Healthcare appointment booking and provider scheduling.
- :doc:`customer_relationship_management_system`: Lead funnels, customer dossiers, and billing.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, PCI-DSS payment security, and data privacy.

