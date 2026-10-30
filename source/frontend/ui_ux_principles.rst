.. _ui-ux-principles:

UI/UX Principles for Application Interfaces
============================================

.. figure:: assets/ui-ux-principles-for-application-interfaces-topic-map.svg
   :alt: An annotated form illustrates a clear task heading, visible field label, high-contrast
         primary action, and a validation message explaining how to recover. The UI hierarchy
         supports the user goal; review checks whether real users understand and complete the task.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use hierarchy, consistent controls, and actionable feedback.

Overview
--------

Usable interfaces help people understand what matters, predict how controls
behave, and recognize the result of each action. Apply these principles to web
and mobile interfaces during design, implementation, and review.

Simplicity
----------

Keep each screen focused on its primary task.

- Show the controls and information needed for the current step.
- Move uncommon options behind clearly labelled secondary actions or
  progressive disclosure.
- Use familiar language instead of internal product terminology.
- Remove decorative or repeated elements that compete with the main action.

Simplicity does not mean hiding required information. A simple interface still
makes important choices, constraints, and consequences clear.

Consistency
-----------

Use the same component, label, icon, and interaction pattern for the same
purpose throughout the product.

- Give actions consistent names. Do not alternate between labels such as
  ``Add``, ``Create``, and ``New`` without a meaningful distinction.
- Keep button hierarchy, form validation, spacing, and navigation behavior
  predictable.
- Reuse a shared design system instead of recreating common controls on every
  screen.
- Follow platform conventions unless a different behavior has a clear user
  benefit.

Consistency helps users transfer what they learned on one screen to the next.
It also reduces implementation drift between teams.

Visual Hierarchy
----------------

Guide attention to the most important information first.

Build hierarchy with:

- Position and reading order
- Heading levels and type size
- Spacing and grouping
- Contrast and visual weight
- A restrained primary action

Do not rely on color alone to communicate importance or state. The document
structure and focus order should remain meaningful for keyboard and assistive
technology users.

Readability and Display Text
----------------------------

Not every piece of text has the same job. Body copy, labels, form errors,
navigation, and primary actions must remain easy to read. Display text, brand
marks, posters, and hero treatments can sometimes use lower readability to
create mood, rhythm, or visual identity.

Use intentional readability reduction only when:

- The text is decorative or secondary.
- The primary task remains clear without decoding it.
- Important information is repeated in readable text nearby.
- Contrast, text size, and spacing still meet accessibility expectations.
- The effect supports the message instead of making the interface harder to
  use.

When a user needs to decide, buy, submit, recover from an error, or understand
a system state, prioritize clarity over visual drama.

Feedback
--------

Show the outcome and current state of an interaction within a reasonable time.

Useful feedback includes:

- A pressed, selected, or disabled control state
- A loading or progress indicator for work that is not immediate
- A success message after an operation completes
- A specific validation message beside invalid input
- An error message that explains what happened and how to recover

Dynamic status messages must also be available to assistive technologies.
Use appropriate native HTML or an ARIA live region instead of communicating
the result only through color or animation.

.. code-block:: html

   <p role="status" aria-live="polite">
     Your changes were saved.
   </p>

Review Checklist
----------------

- Can a first-time user identify the primary task and action?
- Do repeated controls look and behave consistently?
- Does the reading order match the visual hierarchy?
- Is every loading, success, empty, and error state designed?
- Can status and validation messages be perceived without relying on color?
- Can the interface be used with a keyboard and at increased zoom?

Related Topics
--------------

- :doc:`Frontend Components <components>`
- :doc:`Frontend Design and Practice Resources <resources>`
- `Nielsen Norman Group usability heuristics
  <https://www.nngroup.com/articles/ten-usability-heuristics/>`__
- `WCAG 2.2 status messages
  <https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html>`__
