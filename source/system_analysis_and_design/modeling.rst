Modeling and Diagrams
=====================

Models make assumptions visible before implementation. Choose a diagram for
the question it answers, label its boundary, and keep it consistent with the
requirements. A small, accurate diagram is more useful than a large diagram
that tries to show every detail.

Start with the :doc:`Software Requirements Specification
<software_requirements_specification>` for identified, testable requirements.

Choose the right view
---------------------

.. list-table:: Common analysis and design diagrams
   :header-rows: 1
   :widths: 21 39 40

   * - Diagram
     - Question it answers
     - Include
   * - Use case diagram
     - Who interacts with the system, and toward which goals?
     - Actors, the system boundary, and user goals. Keep detailed rules in
       use case text or acceptance criteria.
   * - Data flow diagram (DFD)
     - Where does information enter, move, get transformed, and persist?
     - External entities, processes, data stores, and named data flows.
       A DFD shows data movement rather than control-flow timing.
   * - Entity relationship diagram (ERD)
     - What data must be stored, and how are records related?
     - Entities, identifiers, relationships, and cardinalities. Add key
       attributes when they clarify a business rule.
   * - UML diagram
     - Which behavior or structure needs a precise view?
     - Select a UML type for the question: a sequence diagram for interactions,
       a class diagram for domain structure, or a state machine for lifecycle
       transitions.

Apply the views to one example
------------------------------

For an appointment booking system, begin with a **use case view**: patient and
staff are actors; search availability, reserve a slot, and cancel a booking
are goals inside the booking system boundary. Describe the cancellation cutoff
in the requirements, not as another actor.

A **DFD** can then show the patient sending a booking request to a reservation
process, the process reading available slots, writing a booking, and returning
confirmation. Name each flow by the data it carries. If an external calendar
owns availability, draw it outside the system boundary and show the exchange.

An **ERD** can represent Patient, Slot, and Booking, with Booking referring to
one Patient and one Slot. Record whether a Slot may have zero or one active
Booking; that rule needs enforcement in the data design. See :doc:`SQL
<../sql/index>` for relational keys and constraints.

A **UML sequence diagram** can explore the reservation race: two requests
attempt to reserve the same slot, but the service and database allow only one
commit. A state machine is useful if a booking moves through pending,
confirmed, cancelled, and expired states. Pick the view that exposes the risk
you are investigating; you do not need every diagram type for every feature.

Review the model
----------------

Check each diagram against the :doc:`requirements
<software_requirements_specification>`:

1. Can a stakeholder recognize the actors, data, and system boundary?
2. Does each important flow or relationship support a stated requirement?
3. Are ownership, cardinality, and failure cases unambiguous?
4. Do the diagram and written rules agree after changes?

Use the resulting boundaries to guide :doc:`system architecture
<system_design>` and :doc:`API design <../backend/api>`.
