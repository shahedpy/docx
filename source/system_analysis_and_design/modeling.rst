.. _modeling:

Modeling and Diagrams
=====================

Models make architectural assumptions visible, testable, and reviewable before
teams commit to implementation code, database schemas, or deployment topology.
A diagram is not merely decorative documentation; it is a formal communication
tool that answers specific questions about user intent, data movement, structural
contracts, or state transitions. A small, precise diagram that clearly defines
its system boundary is far more valuable than a sprawling diagram that attempts
to depict every internal component simultaneously.

Start with the :doc:`system analysis <system_analysis>` to define the problem
and stakeholders, followed by the :doc:`Software Requirements Specification
<software_requirements_specification>` to establish verified functional and
quality obligations. Use this guide to select and construct behavioral models
(:ref:`Use Case Diagrams <use-case-diagram>`) and structural models
(:ref:`Class Diagrams <class-diagram>`), then proceed to :doc:`System Design
<system_design>` for distributed architecture, data boundaries, and scaling.

Choose the right view
---------------------

In software engineering, modeling divides fundamentally into two complementary
perspectives: **behavioral views** (how the system behaves, who interacts with
it, and how messages flow over time) and **structural views** (how entities are
composed, how data is organized, and which contracts govern runtime objects).

.. list-table:: System analysis and design diagram taxonomy
   :header-rows: 1
   :widths: 22 24 34 20

   * - Diagram type
     - Modeling category
     - Primary question answered
     - Key building blocks
   * - :ref:`Use case diagram <use-case-diagram>`
     - Behavioral / Scope
     - Who interacts with the system, and toward which observable business goals?
     - Primary actors, secondary systems, system boundary, use cases, ``<<include>>``, ``<<extend>>``.
   * - :ref:`Class diagram <class-diagram>`
     - Structural / Static
     - Which domain entities, attributes, methods, and relationships form the object model?
     - Classes, interfaces, compartments, visibility (``+``, ``-``, ``#``), associations, aggregation, composition, inheritance.
   * - Sequence diagram
     - Behavioral / Dynamic
     - In what exact chronological order do objects and services exchange messages?
     - Lifelines, synchronous/asynchronous messages, activation bars, reply returns, loops, alt fragments.
   * - Data flow diagram (DFD)
     - Behavioral / Informational
     - Where does data enter, move, transform, and persist across process boundaries?
     - External entities, processes, data stores, named data flows (independent of control flow timing).
   * - Entity relationship diagram (ERD)
     - Structural / Data storage
     - What persistent tables or collections must exist, and how do primary and foreign keys relate?
     - Entities, primary keys, foreign keys, relationships, cardinalities (1:1, 1:N, M:N).
   * - State machine diagram
     - Behavioral / Lifecycle
     - Which discrete states can an entity occupy, and which events or guards trigger transitions?
     - Initial state, states, events, transition guards, terminal state, transition actions.

.. _use-case-diagram:

Use Case Diagrams: Behavioral Scope and System Boundaries
---------------------------------------------------------

A **Use Case Diagram** captures the functional scope of a system from the
perspective of its external users and collaborating systems. It establishes the
**system boundary**, separating responsibilities owned by the software under
design from external actors. In requirements engineering, use case diagrams
serve as the graphical index to the functional requirements specified in the
:doc:`SRS <software_requirements_specification>`.

Core building blocks of a use case model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **System Boundary:** Represented as a labeled rectangle enclosing all use
   cases. Anything inside the boundary is within the scope of the engineering
   team to design, develop, and maintain. Anything outside the boundary represents
   an external actor or third-party service.
2. **Primary Actors:** Human users (or external systems) who initiate a use case
   to achieve a measurable, observable goal. Drawn conventionally as stick figures
   or labeled actor boxes on the left side of the boundary. Examples include
   *Patient*, *Clinician*, *Store Customer*, or *Billing Administrator*.
3. **Secondary (Supporting) Actors:** External systems, background daemons, or
   third-party platforms that the system interacts with to complete a use case.
   Drawn on the right side of the boundary, often designated with the stereotype
   ``<<system>>``. Examples include *Payment Gateway (PCI-DSS)*, *Calendar Sync
   (CalDAV)*, and *Notification Dispatcher (SMS/Email)*.
4. **Use Cases:** Ellipses inside the boundary representing discrete, end-to-end
   units of business value. A use case must represent a complete task that leaves
   the system in a consistent state, not an isolated UI click, form field edit,
   or atomic database query.

UML 2.5 relationship semantics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

UML 2.5 defines precise semantics for relationships connecting actors and use cases:

- **Actor-to-Use Case Association:** A solid line connecting an actor to a use
  case. It indicates that the actor participates in the interaction. An arrow
  can optionally indicate which party initiates the dialogue.
- **«include» Dependency:** A dashed directed line with an open arrowhead
  pointing from the base use case to the included use case, labeled with the
  guillemet stereotype ``<<include>>``. The included behavior is **mandatory and
  unconditional**; the base use case cannot complete without executing the
  included use case. This pattern factors out shared, reusable sub-routines
  (e.g., identity authentication, token verification, or eligibility validation).
- **«extend» Dependency:** A dashed directed line with an open arrowhead pointing
  from the extending use case to the base use case, labeled with the stereotype
  ``<<extend>>``. The extending behavior is **optional or conditional**; it
  executes only when specific runtime guard conditions evaluate to true at a
  declared **Extension Point** on the base use case.
- **Actor Generalization:** A solid line with a hollow triangle pointing from a
  specialized actor to a generalized actor. The specialized actor inherits all
  use case associations of the generalized actor while having access to
  role-specific use cases.

.. figure:: assets/use-case-diagram-architecture.svg
   :alt: Use Case Diagram Architecture and System Boundary
   :align: center
   :width: 100%

   Architectural use case diagram for a clinical appointment and telehealth platform. Primary human actors on the left interact across the system boundary with core use cases, which reuse mandatory routines via ``<<include>>`` and branch conditionally via ``<<extend>>``, integrating with secondary external services on the right.

Practical application: Clinical appointment and telehealth platform
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the clinical appointment platform illustrated above:

1. **Patient / Client (Primary Actor):** Initiates `Search Available Slots`,
   `Book Appointment Slot`, and `Cancel / Reschedule Booking`.
2. **Clinician / Doctor (Primary Actor):** Initiates `Manage Practitioner Schedule`
   and participates in `Cancel / Reschedule Booking`.
3. **Mandatory Inclusions (<<include>>):**
   When executing `Book Appointment Slot`, the system unconditionally executes
   `Authenticate & Verify Identity` and `Validate Insurance Eligibility`.
   Neither the patient nor the system may bypass insurance verification or
   authentication during booking.
4. **Conditional Extension (<<extend>>):**
   `Configure Telehealth Video` extends `Book Appointment Slot` at the declared
   extension point `onTelehealthRequested`. This routine executes **only if**
   the guard condition `[guard: is_virtual == true]` evaluates to true. If the
   patient selects an in-person appointment, the extension does not run.
5. **Secondary Systems:**
   `Book Appointment Slot` communicates directly with `Payment Gateway` (to
   tokenize cards and authorize copays), `Calendar Sync` (to block the clinician's
   external Google/Exchange calendar), and `Notification Engine` (to dispatch
   confirmation emails and SMS reminders).

Detailed use case specification
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A diagram shows scope; a written specification defines the testable contract.
Every critical use case in the diagram should have a corresponding specification:

.. list-table:: Formal Use Case Specification: UC-02 Book Appointment Slot
   :header-rows: 1
   :widths: 22 78

   * - Field
     - Specification detail
   * - Use Case ID & Name
     - **UC-02: Book Appointment Slot**
   * - Primary Actor
     - Patient / Client
   * - Secondary Actors
     - Payment Gateway (Stripe), Calendar Sync (CalDAV), Notification Dispatcher
   * - Trigger
     - Patient selects an available time slot and clicks "Confirm Booking".
   * - Preconditions
     - 1. Patient is authenticated (or initiates authentication via ``<<include>>`` UC-04).
       2. Selected appointment slot is currently marked unreserved in cache/database.
   * - Postconditions
     - 1. Appointment record is persisted with status ``CONFIRMED``.
       2. Slot is locked to prevent concurrent double-booking.
       3. Payment authorization receipt is recorded.
       4. Calendar invitation is dispatched.
   * - Main Success Scenario (MSS)
     - 1. Patient reviews selected practitioner, clinic branch, and appointment time.
       2. System invokes ``<<include>>`` UC-04 to verify authentication session.
       3. System invokes ``<<include>>`` UC-05 to validate active insurance policy.
       4. System evaluates extension point ``onTelehealthRequested``; if virtual, invokes ``<<extend>>`` UC-06.
       5. System places an atomic 120-second reservation lock on the appointment slot.
       6. System requests payment authorization from Payment Gateway.
       7. Payment Gateway returns authorization token and transaction reference.
       8. System persists confirmed booking, releases reservation lock, and transitions slot to reserved.
       9. System asynchronously publishes ``BookingConfirmedEvent`` to trigger Calendar Sync and Notification Dispatcher.
       10. System renders booking confirmation reference to the patient.
   * - Extensions / Exceptions
     - **3a. Insurance Ineligible:** System prompts patient to update policy or proceed with self-pay credit card.
       **5a. Slot Concurrently Reserved:** System notifies patient that the slot was reserved by another user, cancels lock, and suggests adjacent slots.
       **6a. Payment Declined:** System prompts patient for alternate card; if unresolved within 120 seconds, lock expires and slot returns to pool.

Architectural pitfalls in use case modeling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **The Functional Decomposition Anti-Pattern:** Treating use cases as sequential
  programming procedures or sub-functions (e.g., creating separate use cases for
  `Enter Card Number`, `Click Submit`, `Validate Expiration Date`). A use case must
  be a goal that delivers complete value to the actor.
- **CRUD Proliferation:** Creating four separate use cases (`Create Booking`,
  `Read Booking`, `Update Booking`, `Delete Booking`) instead of encapsulating the
  lifecycle within `Book Appointment Slot` and `Cancel / Reschedule Booking`.
- **Inverted Relationship Arrows:** In UML, ``<<include>>`` points from the base
  use case to the supplier (sub-routine), whereas ``<<extend>>`` points from the
  extending use case **back to the base use case** it modifies. Inverting these
  arrows creates confusion during implementation.
- **Omitting System Boundaries:** Floating use cases without an explicit system
  boundary makes it impossible to distinguish internal application responsibilities
  from external third-party software.

---

.. _class-diagram:

Class Diagrams: Structural Domain Modeling and Object Contracts
---------------------------------------------------------------

While use case diagrams describe external functional behavior, **Class Diagrams**
formalize the internal structural architecture. A class diagram models the
static structure of an object-oriented domain: its classes, interfaces,
attributes, operations, visibility constraints, and relationships. It bridges
the gap between requirements analysis and actual software code, directly informing
domain-driven design (DDD) entities, database schemas, and API data models.

Class anatomy and UML compartments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In UML 2.5, a class is represented as a box divided into three horizontal
compartments:

1. **Header Compartment (Classifier Name & Stereotypes):**
   Contains the class name, centered in bold. Optional stereotypes indicate the
   classifier's architectural role:
   - ``<<abstract>>``: A base class that cannot be instantiated directly (name formatted in italics).
   - ``<<interface>>``: A pure behavioral contract with operation signatures but no state.
   - ``<<enumeration>>``: A fixed set of discrete constant identifiers.
   - ``<<aggregate root>>``: A Domain-Driven Design root entity that maintains consistency boundaries.
   - ``<<entity>>``: An object defined by its persistent identity rather than its attributes.
   - ``<<value object>>``: An immutable object defined solely by its attribute values.
2. **Attributes Compartment:**
   Lists fields and properties formatted according to the UML specification:
   ``visibility name : type [multiplicity] = default_value``
3. **Operations / Methods Compartment:**
   Lists methods and signatures:
   ``visibility name(parameterName : parameterType) : returnType``

Visibility modifiers
~~~~~~~~~~~~~~~~~~~~

UML specifies four visibility levels controlling attribute and operation accessibility:

.. list-table:: UML Visibility Modifiers
   :header-rows: 1
   :widths: 14 18 36 32

   * - Symbol
     - Visibility
     - Access scope
     - Code equivalent (Java/C#/TypeScript)
   * - ``+``
     - Public
     - Accessible by any class in any package or module.
     - ``public void confirm()``
   * - ``-``
     - Private
     - Accessible only within the declaring class itself.
     - ``private UUID id;``
   * - ``#``
     - Protected
     - Accessible within the declaring class and its subclasses (generalizations).
     - ``protected Money calculateBaseFee()``
   * - ``~``
     - Package / Default
     - Accessible only by classes within the same package or namespace.
     - ``package-private List<Slot> slots;``

Relationship semantics and notations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Object-oriented design requires precise distinction between different forms of
coupling and lifecycles:

.. figure:: assets/class-diagram-domain-architecture.svg
   :alt: Class Diagram Domain Architecture and Object Contracts
   :align: center
   :width: 100%

   UML class diagram illustrating the clinical consultation and billing domain. Shows abstract base class specialization, aggregate root encapsulation, composition vs. aggregation lifecycles, and interface realization.

.. list-table:: UML Relationship Taxonomy and Lifecycle Semantics
   :header-rows: 1
   :widths: 18 16 22 44

   * - Relationship
     - UML Notation
     - Lifecycle binding
     - Architectural meaning and implementation
   * - **Generalization**
     - Solid line with hollow triangle pointing to parent
     - Static inheritance (``is-a``)
     - Subclass inherits state and behavior from superclass. ``Patient`` and ``Practitioner`` inherit common fields (``id``, ``fullName``, ``email``) from abstract ``User``.
   * - **Realization**
     - Dashed line with hollow triangle pointing to interface
     - Contract implementation (``implements``)
     - Concrete class implements operation contracts defined by an interface. ``EmailSmsNotifier`` realizes ``NotificationService``.
   * - **Composition**
     - Solid line with **solid filled diamond** at owner
     - Dependent / Cascade (``part-of``)
     - Strong whole-part ownership. The part **cannot exist without the whole**. If the owner is deleted, the parts are deleted (cascade delete). ``AppointmentBooking`` owns ``AppointmentSlot`` and ``ConsultationNote``.
   * - **Aggregation**
     - Solid line with **hollow diamond** at owner
     - Independent / Shared (``has-a``)
     - Weak whole-part relationship. The part **exists independently** of the whole. Deleting the owner does not delete the part. An ``AppointmentBooking`` aggregates a ``PaymentReceipt`` (which must persist independently in financial ledgers).
   * - **Association**
     - Solid line with multiplicity bounds
     - Structural peer link
     - Connects two independent entities. Multiplicity annotations (``1``, ``0..*``, ``1..1``) specify how many instances participate on each side.
   * - **Dependency**
     - Dashed directed line with open arrow
     - Transient / Operational (``<<uses>>``)
     - One class temporarily utilizes another (e.g., as a method parameter, local variable, or injected client). A change to the supplier may require a change to the client.

Multiplicity rules and syntax
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Multiplicity indicators placed near connector endpoints govern structural constraints:

- ``1`` or ``1..1``: Exactly one instance is required.
- ``0..1``: Optional; zero or one instance.
- ``*`` or ``0..*``: Zero to many instances (represented as collections or sets).
- ``1..*``: One to many instances (collection must have at least one element).
- ``m..n``: Specific numerical range (e.g., ``2..4`` players in a game).

Practical application: Healthcare booking and consultation domain model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the domain model shown above:

1. **User Specialization:**
   The abstract base class ``User`` encapsulates shared authentication and identity
   properties. Both ``Patient`` and ``Practitioner`` inherit from ``User`` via
   generalization, adding domain-specific fields such as ``medicalRecordId`` and
   ``licenseNumber``.
2. **Aggregate Root Encapsulation (AppointmentBooking):**
   ``AppointmentBooking`` acts as the DDD Aggregate Root. It guards consistency
   rules: an appointment cannot be confirmed without verifying payment receipt
   status and ensuring the underlying slot is locked.
3. **Composition vs. Aggregation in Action:**

   - **Composition:** ``AppointmentBooking`` has a composition relationship with
     ``ConsultationNote``. The clinical notes recorded during an appointment
     belong strictly to that consultation instance; if the consultation record
     were purged or archived, its notes would not exist independently.
   - **Aggregation:** ``AppointmentBooking`` has an aggregation relationship with
     ``PaymentReceipt``. Even if a booking is cancelled or removed, the financial
     transaction record cannot be erased due to statutory accounting audits.
     It maintains an independent lifecycle.
4. **Interface Realization & Inversion of Control:**
   ``AppointmentBooking`` depends on the abstract interface ``NotificationService``
   via a ``<<uses>>`` dependency. It does not couple directly to the concrete
   ``EmailSmsNotifier``. This adheres to the Dependency Inversion Principle (DIP),
   enabling notifications to switch from email/SMS to push or webhooks without
   altering domain logic.

Domain model code representation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The structural contracts defined in the class diagram map directly to clean
domain entity code:

.. code-block:: java

   // Aggregate Root enforcing invariants
   public class AppointmentBooking {
       private final UUID bookingRef;
       private final Patient patient;                 // Association: 1 Patient
       private final Practitioner doctor;             // Association: 1 Doctor
       private final AppointmentSlot slot;            // Composition: 1..1 Slot
       private PaymentReceipt receipt;                // Aggregation: 0..1 Receipt
       private final List<ConsultationNote> notes;    // Composition: 0..* Notes
       private BookingStatus status;
       private boolean isVirtual;

       public AppointmentBooking(Patient patient, Practitioner doctor, AppointmentSlot slot) {
           this.bookingRef = UUID.randomUUID();
           this.patient = Objects.requireNonNull(patient, "Patient required");
           this.doctor = Objects.requireNonNull(doctor, "Doctor required");
           this.slot = Objects.requireNonNull(slot, "Slot required");
           this.notes = new ArrayList<>();
           this.status = BookingStatus.PENDING;
       }

       // Invariant: Cannot confirm booking without capturing payment
       public void confirm(PaymentReceipt receipt, NotificationService notifier) {
           if (this.status != BookingStatus.PENDING) {
               throw new IllegalStateException("Only pending bookings can be confirmed");
           }
           if (!receipt.isAuthorized()) {
               throw new PaymentFailedException("Valid payment receipt required");
           }
           this.receipt = receipt;
           this.slot.lock();
           this.status = BookingStatus.CONFIRMED;

           // Dependency: invoke decoupled notification service
           notifier.dispatch(new BookingConfirmationMessage(this.patient.getEmail(), this.bookingRef));
       }
   }

Architectural pitfalls in structural modeling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **The God Class / Blob Anti-Pattern:** Concentrating too many attributes and
  responsibilities into a single monolithic class (e.g., an ``AppointmentManager``
  with 80 methods handling database SQL, email formatting, payment parsing, and
  date arithmetic). Decompose responsibilities into cohesive domain entities.
- **Anemic Domain Model:** Creating classes with only public getters/setters and
  zero business methods, moving all validation and invariants into separate
  spaghetti procedural services. The class itself should protect its invariants
  (e.g., `confirm()`, `cancel()`, `reschedule()`).
- **Over-Inheritance (Fragile Base Class):** Forcing deep inheritance trees
  (``User`` → ``Person`` → ``Employee`` → ``Doctor`` → ``Surgeon``) instead of
  favoring composition. Changes in high-level classes risk breaking derived classes.
- **Confusing Composition and Aggregation:** Using aggregation for records that
  must be deleted with their parent, leaving orphan rows in relational databases;
  or using composition for shared financial ledger items, causing inadvertent
  cascade deletions of critical audit trails.

---

Bridging Behavioral to Structural Models
----------------------------------------

System analysis and design is an iterative pipeline where behavioral views feed
structural views, which in turn drive persistent data design and API contracts:

.. list-table:: Traceability Pipeline: From Analysis to Implementation
   :header-rows: 1
   :widths: 20 25 25 30

   * - Phase
     - Primary artifact
     - Appointment example element
     - Downstream translation
   * - 1. Requirements
     - :doc:`SRS <software_requirements_specification>`
     - Requirement FR-002: "Prevent double-booking of an appointment slot."
     - Establishes acceptance criteria and concurrency constraints.
   * - 2. Behavioral scope
     - :ref:`Use Case Diagram <use-case-diagram>`
     - ``Book Appointment Slot`` with included ``Validate Insurance``
     - Defines actors, boundaries, and system interaction flow.
   * - 3. Structural model
     - :ref:`Class Diagram <class-diagram>`
     - ``AppointmentBooking`` composed of ``AppointmentSlot``
     - Defines domain types, visibility, method signatures, and invariants.
   * - 4. Dynamic behavior
     - UML Sequence Diagram
     - Competing requests attempt ``slot.lock()``; one gets lock, one aborts
     - Resolves concurrency, distributed locking, and rollback handling.
   * - 5. Persistent schema
     - :doc:`Database / SQL <database>` (ERD)
     - Tables: ``bookings``, ``slots``, ``payment_receipts``
     - Defines primary/foreign keys, uniqueness constraints, and transaction isolation.
   * - 6. Interface contract
     - :doc:`REST API <../backend/rest_api_design_patterns>`
     - ``POST /api/v1/appointments/bookings``
     - Defines JSON payload schema, HTTP response codes, and idempotency keys.

Model verification and consistency checklist
--------------------------------------------

Before finalizing diagrams and moving into detailed architecture, evaluate the
model against this verification checklist:

1. **Boundary Recognition:** Can non-technical stakeholders look at the use case
   diagram and immediately identify what is inside the application boundary
   versus external third-party software?
2. **Actor Goal Alignment:** Does every use case represent an observable user
   goal that delivers business value, rather than a single UI action or CRUD step?
3. **Relationship Direction:** Are ``<<include>>`` arrows pointing toward the
   included utility, and ``<<extend>>`` arrows pointing back toward the base use case?
4. **Encapsulation & Invariants:** Do domain classes protect their internal
   state with private fields (``-``) and public business methods (``+``) that
   enforce domain rules?
5. **Lifecycle Ownership:** Are composition (solid diamond) and aggregation
   (hollow diamond) used accurately according to whether parts survive whole deletion?
6. **Interface Decoupling:** Are external integrations and secondary dependencies
   modeled through abstract interfaces (``<<interface>>``) with realization
   connectors to support testability and modularity?
7. **Traceability:** Does every persistent entity in the class diagram trace back
   to a verified requirement in the :doc:`SRS <software_requirements_specification>`?

Continue with :doc:`System Design <system_design>` to structure service boundaries,
caching, resilience, and scale, and explore :doc:`System Design Core Concepts
<system_design_concepts>` for fundamental building blocks and architectural matrices.
