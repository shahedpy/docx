.. _integration-testing:

Integration Testing
====================

Integration testing checks whether tested units, components or subsystems
work correctly when connected. The focus moves from individual behavior to
interface contracts, message order, shared data and failure propagation.

**Example:** A payment service works alone, but the order service sends
currency as BDT while the payment service expects USD.

Integration Fundamentals
-------------------------

Interface Contracts
~~~~~~~~~~~~~~~~~~~~

An interface contract defines the data, sequence, timing and error behavior
that two connected parts must follow.

- Check field names, units, ranges, response codes and timeout rules.
- Record the exact request and response when reporting an interface defect.

**Example:** A temperature sensor sends Celsius, but the controller
interprets the number as Fahrenheit.

.. list-table:: Integration faults in practice
   :header-rows: 1
   :widths: 20 30 30

   * - Fault
     - Tester action
     - Evidence
   * - Wrong data format
     - Send valid and invalid payloads
     - Request, response and parser log
   * - Wrong call sequence
     - Change message order
     - State transition and error code
   * - Timeout mismatch
     - Delay the dependency
     - Elapsed time and retry count
   * - Partial failure
     - Return incomplete data
     - User result and stored state

Integration Granularity
~~~~~~~~~~~~~~~~~~~~~~~~

Granularity determines how much is integrated at each step:

- **Fine-grained** integration localizes defects more easily but needs more
  scaffolding.
- **Coarse-grained** integration is faster to assemble but failures are
  harder to diagnose.

Integration Strategies
-----------------------

Big-Bang Integration
~~~~~~~~~~~~~~~~~~~~~

All components are combined at once.

.. list-table::
   :header-rows: 1
   :widths: 35 35

   * - Advantage
     - Risk
   * - Little planning for intermediate builds
     - Many interactions fail together; isolation is difficult

Incremental Integration
~~~~~~~~~~~~~~~~~~~~~~~~

Components are added one at a time, testing after each addition.

.. list-table::
   :header-rows: 1
   :widths: 35 35

   * - Advantage
     - Risk
   * - Failures can be linked to the latest addition
     - Needs stubs, drivers and integration planning

.. admonition:: Worked example — incremental checkout integration

   An online store connects three components: a **Checkout** module, an
   **Inventory Database**, and a third-party **Payment SDK** (source code
   unavailable). Successful payment must create one order and reduce stock once;
   failed payment must do neither.

   **Step 1: Connect Checkout to Payment SDK**

   - **Configuration:** Use an *Inventory Stub* that simulates available stock
     and a test driver that triggers checkout requests.
   - **Interaction:** Checkout calls the Payment SDK with order amount and customer token.
   - **Expected result:** Payment SDK returns authorization; Checkout creates
     a single pending order record. If payment fails, the order is cancelled.
     Verifies payment contract and state handling without risking inventory corruption.

   **Step 2: Add the Inventory Database**

   - **Configuration:** Connect the real inventory database to the verified
     Checkout–Payment SDK subsystem.
   - **Interaction:** Upon receiving payment authorization from the SDK,
     Checkout initiates stock deduction in the inventory database.
   - **Expected result:** Stock decrements by exactly the purchased quantity
     once. If payment times out or fails, neither order is finalized nor stock
     reduced.

Top-Down Integration
~~~~~~~~~~~~~~~~~~~~~

Begins with high-level control components and adds lower-level components
gradually.

- Stubs simulate lower components that are not yet integrated.
- Early tests validate architecture and major control flow.
- Low-level utility behavior appears late.

Bottom-Up Integration
~~~~~~~~~~~~~~~~~~~~~~

Begins with low-level utilities and services, then adds higher-level
components.

- Drivers simulate callers until higher components arrive.
- Low-level processing receives early detailed testing.
- The complete user flow appears late.

Sandwich (Hybrid) Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Develops top-down and bottom-up streams in parallel and joins them in the
middle.

- Can shorten integration time for layered systems.
- Coordination, interfaces and test scaffolding become more complex.

.. list-table:: Integration techniques compared
   :header-rows: 1
   :widths: 18 28 35

   * - Technique
     - Main test aid
     - Best early evidence
   * - Top-down
     - Stubs
     - Control flow and architecture
   * - Bottom-up
     - Drivers
     - Utilities and service behavior
   * - Hybrid
     - Stubs and drivers
     - Parallel evidence across layers

.. admonition:: Worked example — integration strategy

   A three-layer system has a stable database service, an incomplete business
   layer and a ready user interface prototype. Management wants early
   evidence of the user flow without waiting for the database integration.

   ===============  ================================================
   Aspect           Analysis
   ===============  ================================================
   Strategy         Top-down integration gives early evidence of UI
                    and control flow.
   Test doubles     Use stubs for unfinished business and data
                    services.
   Remaining risk   Real database behavior, performance and low-level
                    error handling remain unverified.
   ===============  ================================================

Hardware and Software Integration
----------------------------------

Hardware and software integration checks whether software controls and reads
a physical device correctly under real timing and operating conditions.

- Test drivers, protocols, calibration, power states and safe recovery.
- Start with a simulator, then move to representative hardware.

**Example:** A fingerprint reader returns a delayed result. The access
controller must avoid unlocking the door twice.

.. list-table:: Hardware–software integration risks
   :header-rows: 1
   :widths: 20 30 30

   * - Risk
     - Practical test
     - Expected evidence
   * - Timing
     - Delay or burst sensor data
     - Latency and missed deadline
   * - Representation
     - Use minimum and maximum raw values
     - Correct unit conversion
   * - Device state
     - Disconnect and reconnect device
     - Safe recovery and log
   * - Environmental change
     - Vary power or signal quality
     - Stable or controlled degradation

Progressive Integration Environments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 40 35

   * - Environment
     - Description
     - Example
   * - Simulator
     - Software that imitates a real device
     - Testing car-control software using a virtual car
   * - Bench rig
     - Lab setup with selected real hardware
     - Testing an ECU with sensors on a lab bench
   * - Representative device
     - Real or near-real device matching production
     - Testing an app on the same phone model users will use
   * - Operational setup
     - Complete system in its actual environment
     - Testing a vehicle system under normal driving conditions

Controllability is strongest early. Realism increases as testing moves toward
the operational setup.

Integration Testing Phases
---------------------------

Integration testing phases organize connections from controlled interface
checks to the complete integrated system.

- Define entry and exit criteria for every phase.
- Keep logs and correlation IDs so a tester can follow one transaction across
  components.

**Example:** A smart meter project tests the API first, then one meter, then
a building gateway, and finally the complete billing system.

.. list-table:: Integration phases — entry and exit criteria
   :header-rows: 1
   :widths: 22 30 30

   * - Stage
     - Entry example
     - Exit example
   * - Interface readiness
     - Approved schema and simulator
     - Contract cases pass
   * - Incremental assembly
     - Stable component builds
     - Critical interactions pass
   * - Subsystem testing
     - Connected test environment
     - Business paths and recovery pass
   * - System readiness
     - Complete integrated build
     - No unresolved blocker

.. admonition:: Worked example — campus access system integration

   A campus access system combines card readers, physical door controllers, a
   vendor biometric SDK and a cloud authorization service. Single-door tests
   pass. With 40 doors active, delayed reader messages trigger duplicate unlock
   requests. Furthermore, door controller firmware B interprets the SDK's new
   timeout code incorrectly, and at 2,000 concurrent users, p95 unlock latency
   climbs to 4.8 seconds.

   ====================  ======================================================
   Integration area      Strategy and expected evidence
   ====================  ======================================================
   Phase progression     Execute interface contracts first, test on a bench rig
                         with one reader and controller, assemble a multi-door
                         subsystem, and finally test the full cloud-connected
                         environment. Preserve correlation IDs across events.
   Vendor SDK testing    Verify error codes, timeouts, version updates and
                         offline fallback across every supported firmware build.
   System test types     Apply **robustness testing** for reader delays and
                         duplicate prevention, **interoperability testing** for
                         firmware-SDK compatibility, and **performance and
                         scalability testing** for p95 response time and door
                         capacity limits.
   ====================  ======================================================

Off-the-Shelf Component Testing
---------------------------------

Off-the-shelf (COTS) component testing evaluates software supplied by another
organization when its source code may be unavailable.

- Test the exact version, configuration and usage context.
- Do not rely only on the supplier's test report. Verify the behavior your
  product depends on.

**Example:** A biometric SDK update changes an error code and breaks the
application's retry logic.

.. list-table:: COTS test focus areas
   :header-rows: 1
   :widths: 20 35 25

   * - Area
     - Tester checks
     - Result
   * - Contract
     - Inputs, outputs and errors
     - Conformance record
   * - Configuration
     - Supported options and platform
     - Approved baseline
   * - Upgrade
     - Old and new versions
     - Compatibility difference
   * - Failure behavior
     - Timeout and unavailable service
     - Fallback and recovery

.. admonition:: Worked example — vendor Payment SDK test suite

   An e-commerce system integrates a third-party payment gateway SDK whose source
   code is unavailable. A recent upgrade changed response codes and timeout semantics.

   .. list-table:: Vendor SDK test cases
      :class: wrapped-table
      :header-rows: 1
      :widths: 15 35 50

      * - Case ID
        - Condition or Stimulus
        - Expected Result
      * - SDK-01
        - Successful payment with new response code (e.g., HTTP 200 / code ``AUTH_OK``)
        - Application parses new response code correctly, creates exactly one order record, and transitions to confirmation.
      * - SDK-02
        - Delayed payment response (gateway responds after 5.0s local timeout)
        - Application marks transaction as pending/timed out, avoids duplicate retry charges, and handles late reply idempotently.
      * - SDK-03
        - Unavailable gateway service (connection refused or HTTP 503)
        - Application catches connection error gracefully, displays a user-friendly retry message, and preserves shopping cart state.

   **Required information in the test record:**
   Always record the exact SDK library version (e.g. ``v2.4.1-build804``),
   sandbox endpoint URL, merchant credentials ID, timeout configuration
   settings, and network conditions used during testing.

.. admonition:: Worked example — warehouse robot integration

   A warehouse robot system combines cameras, motor controllers, navigation
   software and a third-party mapping library. Individual parts pass. In the
   complete setup, route updates sometimes arrive late, one library upgrade
   changes coordinate precision and response time rises as robots increase
   from 10 to 60.

   ==================  ===============================================
   Question            Suggested answer
   ==================  ===============================================
   Test design         Test contracts, one robot, a small fleet and the
                       operational layout. Use interoperability,
                       robustness, performance and scalability testing.
   Evidence            Report compatibility, recovery, p95, error rate
                       and a capacity curve showing the safe robot
                       limit.
   ==================  ===============================================

Related Topics
--------------

- :doc:`unit_and_component_testing` — testing individual units before
  integration.
- :doc:`system_testing` — testing the complete integrated system.
- :doc:`release_testing` — evaluating a release candidate.
