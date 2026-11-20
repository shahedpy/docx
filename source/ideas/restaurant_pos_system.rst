.. _restaurant-pos-system:

Restaurant POS and Kitchen Display System (KDS)
===============================================

.. figure:: assets/restaurant-pos-system-architecture.svg
   :alt: Architectural diagram of a restaurant POS and kitchen display system illustrating front-of-house order entry, graphical table floor plan, station-based kitchen routing (KDS), split billing, and recipe inventory depletion.
   :align: center
   :width: 100%
   :class: topic-infographic

   A high-throughput restaurant operating platform coordinates touchscreen order registers, table floor plans, multi-station kitchen routing (KDS), split check settlement, and recipe inventory depletion.

Overview
--------

A Restaurant Point of Sale (POS) and Kitchen Display System (KDS) manages the high-stress,
rapid-fire operational workflow of food service establishments, including full-service
restaurants, casual dining, quick-service restaurants (QSR), bars, and ghost kitchens.
During peak dinner service, a restaurant system must process hundreds of order line items
per hour across multiple floor terminals, mobile waiter tablets, and online delivery
aggregators without latency, miscommunication, or order loss.

Restaurant software must bridge two distinct operational zones:

1. **Front-of-House (FOH)**: Cashiers and waitstaff require ultra-fast touchscreen order
   registers, graphical table floor maps, flexible order fulfillment modes (*Dine-In*,
   *Takeaway*, *Delivery*), complex modifier selections, and flexible split-check
   settlement.
2. **Back-of-House (BOH)**: Kitchen chefs, line cooks, and bartenders require automated
   ticket splitting across preparation stations (*Grill*, *Fryer*, *Salad/Pantry*, *Bar*),
   real-time Kitchen Display System (KDS) screens with color-coded preparation timers,
   and instant "86" (out-of-stock) item synchronization.

Furthermore, a production restaurant system must be **local-first and offline-resilient**:
if an internet connection fails in the middle of a Friday evening dinner rush, the POS
terminals must continue taking orders, firing tickets to local kitchen printers, and
recording payments without interruption.

Core System Architecture
------------------------

A production restaurant POS and KDS platform coordinates six core functional modules:

.. list-table:: Core Domain Modules and Responsibilities
   :header-rows: 1
   :widths: 22 38 40

   * - Domain Module
     - Primary Responsibilities
     - Key Business Entities
   * - **FOH Order Register**
     - Fast touchscreen order entry, category filtering, search, fulfillment mode toggles
       (Dine-In, Takeaway, Delivery), customer lookup, and order drafting.
     - ``Order``, ``OrderLineItem``, ``FulfillmentMode``, ``CustomerProfile``
   * - **Floor Plan & Table Manager**
     - Graphical dining room table layout, real-time table occupancy states, seat
       number assignments, and table operations (merge, transfer, split).
     - ``DiningSection``, ``RestaurantTable``, ``TableState``, ``SeatAssignment``
   * - **Kitchen Routing & KDS**
     - Parse order items to station-specific Kitchen Order Tickets (KOT), display prep
       queues on KDS screens, and alert expediter stations when courses are ready.
     - ``KitchenTicket``, ``KitchenStation``, ``KdsTicketItem``, ``ExpoPlate``
   * - **Menu, Modifiers & 86 List**
     - Administer menu hierarchies, nested modifier groups (sizes, toppings, spice level),
       combo bundles, dietary flags, and real-time out-of-stock ("86") toggles.
     - ``MenuItem``, ``ModifierGroup``, ``ModifierOption``, ``ComboDeal``, ``OutOfStockItem``
   * - **Split Billing & Cash Drawer**
     - Item-based, seat-based, or equal headcount check splitting; multi-tender payments;
       tax calculations; and cash drawer X/Z shift audit reconciliations.
     - ``BillSplit``, ``PaymentTender``, ``TaxMatrix``, ``CashDrawerShift``, ``ZReport``
   * - **Recipe Inventory & Sync**
     - Map dishes to raw ingredients via Bill of Materials (BOM), automate inventory
       depletion upon kitchen order fire, and resolve offline sync conflicts.
     - ``RecipeBOM``, ``IngredientStock``, ``StockDepletion``, ``OfflineSyncLog``

Order Register, Modifiers, and Floor Plan Management
----------------------------------------------------

The Front-of-House register is optimized for rapid, touch-friendly interaction:

- **Fulfillment Modes**:

  - *Dine-In*: Linked to a specific table number and seat index; tracks open tabs until
    the party requests the bill.
  - *Takeaway / Counter Pickup*: Immediate payment collection with automated pickup buzzer
    or order call number generation.
  - *Delivery*: Captures customer delivery address, contact phone, and courier dispatch
    status.

- **Nested Modifier Tree**: Menu items frequently require structured customizations:

  .. code-block:: text

     Pizza: Margherita ($14.00)
       ├── Size (Mandatory, Select 1): Large (+$4.00)
       ├── Crust (Mandatory, Select 1): Thin & Crispy (+$0.00)
       ├── Extra Toppings (Optional, Multi-Select):
       │     ├── Mozzarella (+$1.50)
       │     └── Fresh Basil (+$0.75)
       └── Cooking Instruction: "Extra crispy, well done"

- **Graphical Floor Plan & Table State Machine**: The visual floor map displays dining
  sections (Main Dining Room, Bar Counter, Patio, VIP Room). Tables cycle through distinct
  states:

  1. ``VACANT``: Available for incoming guests.
  2. ``OCCUPIED``: Guests seated; menu presented.
  3. ``ORDER_PLACED``: KOT fired to kitchen; meal in preparation.
  4. ``BILL_REQUESTED``: Check printed and presented to table; tab locked against new items.
  5. ``DIRTY``: Guests departed; awaiting bussing and sanitization before returning to Vacant.

- **Table Operations**: Waiters can merge multiple tables for large parties, transfer an
  active tab from Table 4 to Table 12, or move individual seats from one table to another.

Kitchen Order Ticket (KOT) Routing and Kitchen Display System (KDS)
-------------------------------------------------------------------

The bridge between ordering and food preparation relies on automated station routing:

- **Intelligent Ticket Splitting**: When an order containing a Martini, Ribeye Steak,
  French Fries, and Caesar Salad is placed, the routing engine splits the ticket:

  - *Bar Station KDS*: 1x Dry Martini (Beverage).
  - *Grill Station KDS*: 1x Ribeye Steak, Medium Rare (Hot Entree).
  - *Fry Station KDS*: 1x Truffle Fries (Hot Side).
  - *Salad/Pantry KDS*: 1x Caesar Salad (Cold Starter).

- **Kitchen Display System (KDS) Workflow**: Kitchen line cooks view digital ticket
  cards organized chronologically:

  - *Green header*: Order queued within standard prep time (&lt; 10 minutes).
  - *Yellow header*: Approaching threshold (10–15 minutes).
  - *Red blinking header*: Delayed ticket exceeding service SLA (&gt; 15 minutes).
  - Line cooks interact via physical stainless-steel bump bars or capacitive touchscreens,
    bumping items from ``QUEUED`` to ``IN_PREP`` to ``PLATED``.

- **Expediter (Expo) Station**: The expediter screen acts as the master quality gate.
  It shows the master order and highlights whether all child station tickets (Grill,
  Fryer, Salad) are plated. When all components arrive at the pass, the expo bumps the
  order, notifying the server via floor screen or smartwatch paging.
- **Real-Time "86" List (Out of Stock)**: If the kitchen runs out of Salmon, the chef
  presses "86 Salmon" on the KDS. The event broadcasts across the local WebSocket/MQTT
  bus, instantly disabling Salmon across all front-of-house register terminals and digital
  ordering menus within 50 milliseconds.

Split Checks, Multi-Tender Payments, and Cash Drawer Audits
-----------------------------------------------------------

Bill settlement in full-service dining is notoriously complex:

- **Three Split-Check Mechanisms**:

  1. *Equal Split by Headcount*: The bill total is divided equally among $N$ guests.
     The engine handles odd-cent rounding reconciliation (e.g., $100.00 split 3 ways
     becomes $33.34 + $33.33 + $33.33).
  2. *Split by Seat / Item*: Each customer pays specifically for the items they ordered.
     Shared appetizer items (e.g., Nachos) can be divided evenly across participating seats.
  3. *Custom Dollar Amounts*: A customer contributes $50 in cash, while the remaining balance
     is charged to a corporate credit card.

- **Multi-Tender Payments**: Supports cash, credit/debit card EMV chip terminals, mobile
  NFC wallets (Apple Pay, Google Pay), gift cards, and house accounts.
- **Cash Drawer Float and X/Z Shift Reports**:

  - *Opening Float*: Cashier counts and logs the initial drawer bank (e.g., $200.00 in coins
    and bills).
  - *Paid-Ins / Paid-Outs*: Records mid-shift petty cash drops or cash vendor deliveries.
  - *Mid-Shift X-Report*: Real-time audit snapshot of expected vs. actual drawer balance
    without resetting registers.
  - *End-of-Shift Z-Report*: Formal shift close. Performs a blind count, calculates cash
    over/short discrepancies, locks the drawer, and prints an end-of-day audit slip.

Recipe Bill of Materials (BOM) and Automated Stock Depletion
------------------------------------------------------------

Accurate food cost accounting requires tracking inventory at the raw ingredient level:

- **Recipe Bill of Materials (BOM)**: Each menu dish is mapped to inventory items:

  .. code-block:: text

     Cheeseburger (Menu Item)
       ├── Brioche Bun: 1.0 unit
       ├── Ground Beef Patty: 180 grams
       ├── Cheddar Cheese Slice: 1.0 unit
       ├── House Special Sauce: 30 milliliters
       └── French Fries: 150 grams

- **Real-Time Stock Depletion**: When an order is fired to the kitchen, the system
  atomically decrements the raw stock balances.
- **Waste and Spoilage Logging**: Managers record dropped plates, expired dairy, or
  kitchen test batches with mandatory reason codes, preserving accurate food variance
  and profit margin metrics.

Local-First Offline Resilience
------------------------------

Food service operations cannot halt when cloud broadband drops:

- **Local POS Gateway Architecture**: Each physical restaurant runs an on-premise local
  micro-server (e.g., a mini PC or primary register terminal running SQLite or local
  PostgreSQL) connected via local Ethernet/Wi-Fi to other register tablets and KDS monitors.
- **Offline Autonomy**: If the internet connection is severed, terminals continue taking
  orders, printing physical KOT tickets over the local LAN, and taking payments.
- **Two-Way Cloud Synchronization**: When cloud connectivity is restored, the local gateway
  syncs offline orders, payments, and stock movements using deterministic Lamport timestamp
  conflict resolution.

Domain Data Model
-----------------

Below is a normalized PostgreSQL relational schema representing the restaurant POS domain:

.. code-block:: sql

   -- Restaurant Tables and Floor Layout
   CREATE TABLE dining_sections (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(50) NOT NULL UNIQUE, -- e.g., Main Floor, Patio, Bar
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE restaurant_tables (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       section_id UUID NOT NULL REFERENCES dining_sections(id),
       table_number VARCHAR(20) NOT NULL UNIQUE,
       capacity INT NOT NULL DEFAULT 4,
       current_status VARCHAR(20) NOT NULL DEFAULT 'VACANT'
           CHECK (current_status IN ('VACANT', 'OCCUPIED', 'ORDER_PLACED', 'BILL_REQUESTED', 'DIRTY')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   -- Menu Items and Nested Modifiers
   CREATE TABLE menu_categories (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL UNIQUE,
       display_order INT NOT NULL DEFAULT 0
   );

   CREATE TABLE menu_items (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       category_id UUID NOT NULL REFERENCES menu_categories(id),
       name VARCHAR(150) NOT NULL,
       sku VARCHAR(50) NOT NULL UNIQUE,
       base_price NUMERIC(10, 2) NOT NULL,
       is_available BOOLEAN NOT NULL DEFAULT TRUE, -- "86" toggle
       kitchen_station VARCHAR(50) NOT NULL DEFAULT 'GRILL' CHECK (kitchen_station IN ('GRILL', 'FRY', 'PANTRY', 'BAR', 'PASTRY')),
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE modifier_groups (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       name VARCHAR(100) NOT NULL, -- e.g., Pizza Size, Choice of Cheese
       min_selection INT NOT NULL DEFAULT 0,
       max_selection INT NOT NULL DEFAULT 1
   );

   CREATE TABLE modifier_options (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       group_id UUID NOT NULL REFERENCES modifier_groups(id) ON DELETE CASCADE,
       name VARCHAR(100) NOT NULL,
       price_delta NUMERIC(8, 2) NOT NULL DEFAULT 0.00
   );

   -- Orders and Fulfillment Modes
   CREATE TABLE orders (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       order_number VARCHAR(30) NOT NULL UNIQUE,
       fulfillment_mode VARCHAR(20) NOT NULL CHECK (fulfillment_mode IN ('DINE_IN', 'TAKEAWAY', 'DELIVERY')),
       table_id UUID REFERENCES restaurant_tables(id),
       server_user_id UUID NOT NULL REFERENCES auth_users(id),
       order_status VARCHAR(30) NOT NULL DEFAULT 'DRAFT'
           CHECK (order_status IN ('DRAFT', 'SUBMITTED', 'IN_KITCHEN', 'SERVED', 'PAID', 'CANCELLED')),
       subtotal NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       tax_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       discount_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       total_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE order_line_items (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       order_id UUID NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
       menu_item_id UUID NOT NULL REFERENCES menu_items(id),
       quantity INT NOT NULL DEFAULT 1,
       unit_price NUMERIC(10, 2) NOT NULL,
       total_price NUMERIC(10, 2) NOT NULL,
       seat_number INT DEFAULT 1,
       special_instructions TEXT,
       item_status VARCHAR(20) NOT NULL DEFAULT 'PENDING' CHECK (item_status IN ('PENDING', 'SENT_TO_KITCHEN', 'PREPPED', 'VOID'))
   );

   CREATE TABLE order_line_modifiers (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       line_item_id UUID NOT NULL REFERENCES order_line_items(id) ON DELETE CASCADE,
       modifier_option_id UUID NOT NULL REFERENCES modifier_options(id),
       charged_price NUMERIC(8, 2) NOT NULL DEFAULT 0.00
   );

   -- Kitchen Order Tickets (KOT) and Station Routing
   CREATE TABLE kitchen_tickets (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       order_id UUID NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
       station VARCHAR(50) NOT NULL,
       ticket_status VARCHAR(20) NOT NULL DEFAULT 'QUEUED' CHECK (ticket_status IN ('QUEUED', 'IN_PREP', 'PLATED', 'BUMPED')),
       fired_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       bumped_at TIMESTAMPTZ
   );

   -- Split Payments and Cash Drawer Audits
   CREATE TABLE payments (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       order_id UUID NOT NULL REFERENCES orders(id),
       tender_type VARCHAR(30) NOT NULL CHECK (tender_type IN ('CASH', 'CREDIT_CARD', 'DEBIT_CARD', 'GIFT_CARD')),
       amount NUMERIC(10, 2) NOT NULL,
       tip_amount NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       cashier_user_id UUID NOT NULL REFERENCES auth_users(id),
       paid_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE cash_drawer_shifts (
       id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
       cashier_user_id UUID NOT NULL REFERENCES auth_users(id),
       opening_float NUMERIC(10, 2) NOT NULL,
       expected_cash NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
       actual_counted_cash NUMERIC(10, 2),
       variance NUMERIC(10, 2),
       status VARCHAR(20) NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'CLOSED')),
       opened_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
       closed_at TIMESTAMPTZ
   );

Core REST and Real-Time Event Protocols
---------------------------------------

Primary REST endpoints handle menu lookups, table operations, and payment settlement:

.. list-table:: Primary POS REST Endpoints
   :header-rows: 1
   :widths: 15 35 50

   * - HTTP Method
     - Endpoint Route
     - Purpose and Governance
   * - ``GET``
     - ``/api/v1/pos/menu``
     - Retrieve active menu categories, items, and modifier trees.
   * - ``POST``
     - ``/api/v1/pos/menu/items/{id}/86``
     - Toggle item availability (86 list) with real-time broadcast.
   * - ``GET``
     - ``/api/v1/pos/tables``
     - Fetch visual floor plan and table occupancy states.
   * - ``POST``
     - ``/api/v1/pos/orders``
     - Create or draft a new order with fulfillment mode and table link.
   * - ``POST``
     - ``/api/v1/pos/orders/{id}/fire-kitchen``
     - Fire order items to kitchen, splitting KOT tickets by station.
   * - ``POST``
     - ``/api/v1/pos/orders/{id}/split-check``
     - Generate split checks by equal headcount, seat index, or item list.
   * - ``POST``
     - ``/api/v1/pos/orders/{id}/pay``
     - Process multi-tender payment and trigger table state change to ``DIRTY``.
   * - ``POST``
     - ``/api/v1/pos/shifts/close-z-report``
     - Perform blind cash drawer count, calculate variance, and generate Z-report.

Real-time kitchen displays and bump bars interact via WebSocket/MQTT events:

.. list-table:: Kitchen Display Event Payloads
   :header-rows: 1
   :widths: 20 20 60

   * - Event Name
     - Target
     - Purpose
   * - ``KDS_NEW_TICKET``
     - Station Display
     - Pushes a newly fired ticket with items, modifiers, seat numbers, and timer.
   * - ``KDS_BUMP_ITEM``
     - Kitchen Line Cook
     - Marks individual station item as completed/plated.
   * - ``KDS_BUMP_TICKET``
     - Expediter (Expo)
     - Marks entire multi-course order as ready for server delivery.
   * - ``TABLE_STATE_UPDATE``
     - Floor Terminals
     - Broadcasts real-time table status changes (Occupied, Billed, Dirty, Vacant).

Implementation Stages
---------------------

Construct this platform in three progressive vertical slices:

Stage 1: Touch POS Register, Table Map, and Order Entry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Touchscreen order register with menu categories, item search, and modifier dialogs.
2. Fulfillment mode toggles: Dine-In, Takeaway, and Delivery.
3. Graphical dining room table map with Vacant, Occupied, and Billed state tracking.
4. Draft order placement, quick invoice generation, and cashier PIN authorization.
5. Basic thermal ESC/POS network printing for guest bills.

Stage 2: Station-Based KOT Routing, Real-Time KDS, and Split Checks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Intelligent ticket splitting routing items to Bar, Grill, Fryer, and Pantry stations.
2. Interactive Kitchen Display System (KDS) screens with color-coded preparation timers.
3. Expediter pass integration aggregating station plates before server notification.
4. Real-time "86" list manager for instant out-of-stock propagation across all screens.
5. Check splitting engine supporting equal headcount and seat-by-seat separation.

Stage 3: Recipe Stock Depletion, Cash Drawer Audits, and Offline Sync
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Recipe Bill of Materials (BOM) mapping menu dishes to raw bulk inventory.
2. Automated inventory decrementing upon kitchen order fire.
3. Cash drawer float management with opening balances, petty drops, and X/Z reports.
4. Local-first edge architecture (IndexedDB / SQLite) enabling ordering during internet loss.
5. Conflict-free two-way synchronization between local POS edge and cloud database.

Verification and Concurrency Edge Cases
---------------------------------------

When auditing a restaurant POS implementation, test these critical operational constraints:

1. **Table Concurrent Modification Lock**:
   Simulate two servers on mobile tablets attempting to add items to Table 6 at the
   exact same second. The backend must enforce distributed row locking or Redis table
   lease locks, ensuring neither waiter's items are silently overwritten.
2. **Double-Void and Unauthorized Comp Protection**:
   Ensure line item voids after an order has been fired to the kitchen require mandatory
   Manager PIN authentication and produce an auditable void KOT ticket at the kitchen
   printer to prevent shrinkage.
3. **Split-Check Odd-Cent Balancing**:
   Verify that dividing an uneven bill (e.g., $100.00 split 3 ways) dynamically rebalances
   the remaining 1 cent to the final payer ($33.34 + $33.33 + $33.33), guaranteeing that the
   sum of split payments precisely equals the ledger total.
4. **Idempotent KOT Ticket Printing**:
   Simulate network retries from a POS terminal to a thermal network receipt printer. The
   print spooler must enforce ticket idempotency keys to ensure chefs do not receive
   duplicate physical tickets for the same fired dish.

Related Topics
--------------

- :doc:`full_stack_projects`: Practice systems catalog by technical difficulty.
- :doc:`clinic_management_system`: Healthcare appointment booking and provider scheduling.
- :doc:`garage_management_system`: Vehicle repair job cards, technician bay allocations, and parts inventory.
- :doc:`../backend/rest_api_design_patterns`: REST standards, idempotency keys, and error handling.
- :doc:`../devops/security`: Role-based access control, PIN security, and network audit logs.
- :doc:`../software_testing/api_testing/index`: Functional and concurrency test suites for POS APIs.

