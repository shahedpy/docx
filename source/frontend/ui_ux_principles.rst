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
behave, and recognize the result of each action. Interface design is not
merely aesthetic styling; it is applied human-computer interaction (HCI) and
cognitive psychology.

When engineers build interfaces, user interactions are governed by both
empirical physical mechanics (how quickly fingers or cursors reach interactive
hitboxes) and subconscious cognitive heuristics (how the brain processes choices,
chunks information in working memory, recognizes familiar layouts, groups spatial
clusters, and spots contrasting focal points).

Apply these foundational principles and psychological laws across web and mobile
interfaces during architecture, layout implementation, and design review.

Core Interface Heuristics
-------------------------

Simplicity
~~~~~~~~~~

Keep each screen focused on its primary task:

- Show the controls and information needed for the current step.
- Move uncommon options behind clearly labelled secondary actions or
  progressive disclosure.
- Use familiar language instead of internal product terminology.
- Remove decorative or repeated elements that compete with the main action.

Simplicity does not mean hiding required information. A simple interface still
makes important choices, constraints, and consequences clear.

Consistency
~~~~~~~~~~~

Use the same component, label, icon, and interaction pattern for the same
purpose throughout the product:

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
~~~~~~~~~~~~~~~~

Guide attention to the most important information first:

- Position and reading order (top-to-bottom, left-to-right for LTR languages).
- Heading levels and type size scale.
- Spacing, padding, and semantic grouping.
- Contrast and visual weight.
- A restrained, prominent primary action.

Do not rely on color alone to communicate importance or state. The document
structure and focus order should remain meaningful for keyboard and assistive
technology users.

Readability and Display Text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Not every piece of text has the same job. Body copy, labels, form errors,
navigation, and primary actions must remain easy to read. Display text, brand
marks, posters, and hero treatments can sometimes use stylized typography to
create mood, rhythm, or visual identity.

Use intentional readability reduction only when:

- The text is decorative or secondary.
- The primary task remains clear without decoding it.
- Important information is repeated in readable text nearby.
- Contrast, text size, and spacing still meet accessibility expectations.
- The effect supports the message instead of making the interface harder to use.

When a user needs to decide, buy, submit, recover from an error, or understand
a system state, prioritize clarity over visual drama.

Feedback
~~~~~~~~

Show the outcome and current state of an interaction within a reasonable time:

- A pressed, selected, or disabled control state.
- A loading or progress indicator for work that is not immediate.
- A success message after an operation completes.
- A specific validation message beside invalid input.
- An error message that explains what happened and how to recover.

Dynamic status messages must also be available to assistive technologies.
Use appropriate native HTML or an ARIA live region instead of communicating
the result only through color or animation.

.. code-block:: html

   <p role="status" aria-live="polite">
     Your changes were saved.
   </p>

Psychological UX Laws and Human Factors
---------------------------------------

User behavior follows established cognitive and perceptual laws. Designing
without accounting for these laws produces interfaces that feel clunky,
confusing, or mentally exhausting. Foundational cognitive and perceptual laws
govern human-computer interaction:

.. _fitts-law:

1. Fitts's Law: Target Size and Movement Distance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *Make important buttons easy to reach.*

Formulated by psychologist Paul Fitts in 1954, Fitts's Law states that the time
required to rapidly move to a target area is a function of the ratio between the
distance to the target and the width of the target:

.. math::

   T = a + b \log_2\left(1 + \frac{D}{W}\right)

Where:

- :math:`T`: Average time taken to complete the movement.
- :math:`a` and :math:`b`: Empirical regression constants determined by the input
  device (e.g., mouse, trackpad, finger, stylus).
- :math:`D`: Distance (amplitude) from the starting point to the center of the target.
- :math:`W`: Width of the target along the axis of motion (the interactive hitbox).
- :math:`\log_2(1 + D/W)`: Known as the **Index of Difficulty (ID)**.

Key frontend implications of Fitts's Law include:

- **Larger Touch Targets**: Small buttons require pinpoint accuracy, resulting in
  cursor hesitation, finger overshoots, and high miss rates. Expanding target width
  (:math:`W`) drastically lowers movement time :math:`T`.
- **Standard Hitbox Dimensions**:

  - **Apple iOS Human Interface Guidelines**: Minimum touch target of :math:`44 \times 44\text{ pt}`.
  - **Google Material Design**: Minimum touch target of :math:`48 \times 48\text{ dp}`.
  - **WCAG 2.2 Success Criterion 2.5.8 (Target Size - Minimum)**: Requires interactive
    targets to measure at least :math:`24 \times 24\text{ CSS pixels}`, with
    :math:`44\text{px}` strongly recommended for primary controls.
- **Screen Edges and "Infinite Width"**: On desktop operating systems, screen edges
  and corners act as physical barriers that catch cursor movement. Because the
  cursor cannot fly past the screen border, edge targets (such as the macOS top
  menu bar or Windows taskbar) effectively have infinite width (:math:`W = \infty`),
  making them extremely fast to click.
- **Mobile Ergonomics and Thumb Zones**: On handheld mobile devices, users navigate
  predominantly with one thumb. Placing primary navigation tabs and high-frequency
  actions within the natural bottom arc of the thumb minimizes travel distance
  (:math:`D`), whereas placing primary controls at the top-left corner maximizes
  strain and reach latency.

.. figure:: assets/fitts-law-target-size.svg
   :alt: Infographic illustrating Fitts's Law (T = a + b log2(1 + D/W)). Compares slow, error-prone pointing at a distant narrow 76px button against rapid acquisition of a larger 44px-tall button at shorter travel distance, paired with mobile thumb arc reach, infinite-width screen edges, and WCAG 2.2 SC 2.5.8 target size guidance.
   :align: center
   :width: 100%
   :class: topic-infographic

   Wider targets and shorter travel distances lower acquisition time and prevent overshoots.

.. _hicks-law:

2. Hick's Law: Choice Architecture and Decision Latency
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *More choices = slower decisions.*

Formulated by William Edmund Hick and Ray Hyman in 1952, Hick's Law (the
Hick-Hyman Law) models cognitive decision latency as a logarithmic function of
the number of available alternatives:

.. math::

   T = b \cdot \log_2(n + 1)

Where:

- :math:`T`: Cognitive reaction and decision time.
- :math:`b`: Empirical constant representing cognitive processing speed.
- :math:`n`: Number of equally probable stimulus options or choices.

When an interface inundates users with 15 unorganized options simultaneously,
decision latency spikes, leading to cognitive fatigue, hesitation, and abandonment
(the "paradox of choice"). Conversely, presenting 3 to 5 curated choices allows
users to process options almost instantaneously.

Key architectural strategies to satisfy Hick's Law:

- **Progressive Disclosure**: Surface only the essential options required for the
  immediate task. Defer advanced, rare, or complex settings behind secondary
  drawers, expandable accordions (``<details>``), or "More options" triggers.
- **Stepped Workflows (Wizards)**: Convert lengthy multi-field processes (such as
  eCommerce checkout, onboarding questionnaires, or cloud provisioning forms) into
  distinct 3- or 4-step sequential stages (e.g., *Shipping → Payment → Review*).
- **Curated Defaults and Tier Limits**: In SaaS pricing grids, limit presented
  options to 3 primary tiers (e.g., *Starter*, *Pro*, *Enterprise*) and pre-select
  a recommended default. Do not force users to parse an exhaustive 50-row feature
  matrix before choosing a plan.
- **Category Grouping**: When an interface must display extensive navigation
  menus (mega-menus), group links into distinct, thematic categories with clear
  headings rather than a flat, alphabetical laundry list.

.. figure:: assets/hicks-law-decision-latency.svg
   :alt: Infographic illustrating Hick's Law (T = b log2(n + 1)). Compares fast ~200 ms selection across 3 options against > 1,400 ms analysis paralysis across 15 choices, paired with the logarithmic reaction curve highlighting the 3 to 5 option sweet spot and progressive disclosure best practices.
   :align: center
   :width: 100%
   :class: topic-infographic

   Hick's Law models logarithmic decision latency as option counts grow; pruning choices accelerates selection.

.. _jakobs-law:

3. Jakob's Law: Mental Models and Platform Familiarity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *Users expect your product to work like products they already know.*

Coined by usability pioneer Jakob Nielsen (co-founder of Nielsen Norman Group),
Jakob's Law points out a fundamental reality:

   *Users spend most of their time on sites and applications other than yours.*

Because individuals spend hours daily interacting with standard software, they
accumulate deep, subconscious mental models regarding how digital controls behave.
When an application conforms to these universal expectations, users navigate
effortlessly without cognitive retraining. When an application defies these conventions
for the sake of novelty, users feel disoriented, frustrated, and slow.

Key real-world expressions of Jakob's Law:

- **Cross-App Navigation Parity**: Major social, video, and commerce platforms
  share near-identical bottom navigation shells:
  - **Slot 1 (Left)**: Home / Discovery feed.
  - **Slot 2**: Search / Explore / Short-form video.
  - **Slot 3 (Center)**: Create / Upload / Primary action (frequently badged with ``+``).
  - **Slot 4**: Activity / Notifications / Subscriptions.
  - **Slot 5 (Right)**: User profile / Account settings / Library.
  Because Instagram, YouTube, TikTok, and Spotify adopt this layout, a user
  opening a new application intuitively knows where to find their profile or
  upload button before reading a single label.
- **Standard Web Conventions**:

  - Company logo located in the top-left corner links to the home page.
  - Shopping cart or bag icon located in the top-right corner.
  - Search bar placed prominently at the top with a magnifying glass icon.
  - Blue, underlined, or contrasting colored text signifies a hyperlink.
  - Form validation errors appear directly beneath or beside the invalid input.

- **When to Innovate vs. When to Follow Convention**:

  - **Follow Convention**: Basic navigation, authentication, search mechanics,
    form inputs, and cart checkouts.
  - **Innovate**: Core domain value, proprietary workflows, visualization of
    unique data, and content delivery.

.. figure:: assets/jakobs-law-mental-models.svg
   :alt: Interactive infographic illustrating Jakob's Law of Internet User Experience. Shows how platforms like Instagram and YouTube adopt identical bottom navigation paradigms, enabling instant mental model transfer and eliminating cognitive retraining.
   :align: center
   :width: 100%
   :class: topic-infographic

   Reusing established navigation paradigms enables immediate mental model transfer without retraining.

.. _law-of-proximity:

4. Law of Proximity: Spatial Grouping and Visual Affinity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *Things placed close together feel related.*

Originating from the Gestalt psychology movement (formalized by Max Wertheimer
in 1923), the Law of Proximity states that objects positioned in close spatial
proximity to one another are automatically perceived as belonging to a collective
group or sharing related functionality.

Human perception groups elements by distance before evaluating their color, shape,
or textual content. In user interface design, whitespace is functional: it establishes
semantic boundaries without requiring explicit borders or heavy divider lines.

Key frontend design practices for proximity:

- **Form Labels and Input Binding**: A field label must always be positioned
  significantly closer to its corresponding input field (e.g., :math:`4\text{--}8\text{px}`)
  than to the preceding field group (e.g., :math:`24\text{--}32\text{px}`). If the
  vertical gap above and below a label is identical, users struggle to determine
  whether the label belongs to the upper or lower field.
- **Card and Component Composition**: Within a content card, group the title,
  byline, and timestamp tightly. Separate the primary text body with a medium gap,
  and separate action buttons (e.g., *Share*, *Bookmark*) with a larger gap.
- **Micro-Spacing Hierarchy**:

  - Tight spacing (:math:`4\text{--}8\text{px}`): Sub-elements of a single unit
    (e.g., icon + badge text, label + input).
  - Medium spacing (:math:`16\text{--}20\text{px}`): Related fields within the same section.
  - Wide spacing (:math:`32\text{--}48\text{px}`): Distinct functional sections or
    independent card modules.

.. _von-restorff-effect:

5. Von Restorff Effect: Visual Distinctiveness and Salience
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *The different element gets noticed and remembered first.*

Also known as the **Isolation Effect**, this cognitive phenomenon was documented
by German psychiatrist Hedwig von Restorff in 1933. Her research revealed that
when multiple homogeneous stimuli are presented simultaneously, the single item
that differs noticeably from the rest (by color, shape, size, or contrast) is
disproportionately more likely to be noticed first and remembered longest.

In interface engineering, the Von Restorff Effect is the primary mechanism for
guiding visual hierarchy and driving user conversion:

- **Primary vs. Secondary Action Dominance**: An interface screen should
  feature only one primary call to action (CTA). Giving the primary button high
  contrast, a solid brand accent fill, and adequate hitboxes ensures it commands
  immediate visual focus. Secondary actions (e.g., *Cancel*, *Learn More*, *Back*)
  should use ghost, outline, or neutral text styling.
- **Tier Elevation in Pricing Grids**: When displaying multiple service tiers,
  elevating the "Recommended" or "Most Popular" plan with an accent border, subtle
  scale increase, distinctive badge, and filled CTA button dramatically increases
  its selection rate.
- **Notification Badges and Status Pips**: Compact, vibrant status chips (such as
  a solid red dot or badge on an inbox icon) instantly alert users to unread messages
  without obscuring the base navigation element.
- **The Visual Clutter Trap**: *If everything is highlighted, nothing stands out.*
  Overusing vibrant accent colors, glowing outlines, and alert banners triggers
  banner blindness and destroys visual hierarchy. Use visual isolation
  selectively and purposefully.

.. figure:: assets/proximity-and-von-restorff-laws.svg
   :alt: Interactive infographic illustrating the Gestalt Law of Proximity and the Von Restorff Isolation Effect. Shows how spatial proximity groups interface controls and how visual distinctiveness commands immediate user focus on primary actions.
   :align: center
   :width: 100%
   :class: topic-infographic

   Spatial proximity conveys semantic affinity; visual distinctiveness directs focus to primary actions.

.. _millers-law:

6. Miller's Law: Working Memory and Information Chunking
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Core Principle:** *Group similar items into meaningful chunks to respect working memory limits.*

Formulated by cognitive psychologist George A. Miller in his 1956 paper
*"The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for
Processing Information"*, Miller's Law observes that the average person can keep
only about :math:`7 \pm 2` (roughly 5 to 9) **chunks** of information in working
(short-term) memory at one time.

**Chunking vs. Arbitrary Item Caps:** Miller's Law is frequently misread as a
rigid rule limiting every navigation bar or menu to at most seven options. In
reality, the capacity limit applies to *meaningful cognitive chunks*, not isolated
raw items. Organizing related controls under clear category headings collapses
a dense list into a few higher-level conceptual buckets that users can scan and
recall quickly without losing items from working memory.

Key frontend applications of Miller's Law and information chunking:

- **Semantic Menu and Settings Grouping**: A flat, ungrouped settings list
  (*Profile*, *Security*, *Billing*, *Notifications*, *Appearance*, *Privacy*,
  *Help*) forces linear scanning because every item competes on the same visual
  level. Grouping those same seven items into three labeled categories—**Account**
  (*Profile*, *Security*, *Privacy*), **Preferences** (*Notifications*,
  *Appearance*), and **Support** (*Billing*, *Help*)—turns an exhaustive scan into
  a fast two-step lookup across three coherent chunks.
- **Sectioned Forms and Fieldsets**: Break long registration, profile, or
  checkout pages into distinct semantic blocks (such as *Personal Details*,
  *Shipping Address*, and *Payment Method*) using native ``<fieldset>`` and
  ``<legend>`` elements instead of presenting an unbroken wall of inputs.
- **Formatted Numbers and Identifiers**: Separate long digit strings and
  verification tokens into small visual chunks—such as phone numbers
  (``+1 (555) 019-2834``), payment card numbers (``4532 8109 2241 9012``), or
  hyphenated recovery codes—so users can read and verify them accurately.
- **Combining Perceptual and Cognitive Grouping**: Pair Miller's Law with the
  :ref:`law-of-proximity` (spatial gaps and containers establish visual
  boundaries) and :ref:`hicks-law` (progressive disclosure trims irrelevant
  options from the active step).

.. figure:: assets/millers-law-chunking.svg
   :alt: Before-and-after comparison illustrating Miller's Law. A flat settings menu with seven competing rows forces linear sequential scanning, whereas organizing the same seven options into three labeled semantic chunks (Account, Preferences, and Support) fits comfortably within human working memory limits.
   :align: center
   :width: 100%
   :class: topic-infographic

   Chunking flat lists into labeled semantic categories keeps navigation within working memory limits.

Practical Frontend Code Standards
---------------------------------

Applying these psychological laws requires explicit frontend CSS architecture.
The following production-tested patterns enforce these laws in modern web applications:

1. Accessible Touch Target Sizing (Fitts's Law)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ensure all interactive controls satisfy the :math:`44\times 44\text{px}` touch target
standard without distorting visual layout:

.. code-block:: css

   /* Accessible touch target wrapper complying with Fitts's Law */
   .btn-primary {
     display: inline-flex;
     align-items: center;
     justify-content: center;
     min-height: 44px;             /* Enforces minimum mobile touch height */
     min-width: 44px;              /* Enforces minimum touch width */
     padding: 12px 24px;           /* Generous tap hitbox */
     border-radius: 8px;
     font-size: 1rem;
     font-weight: 600;
     cursor: pointer;
     transition: background-color 0.15s ease, transform 0.1s ease;
   }

   /* Transparent pseudo-element expanding clickable area for small icon buttons */
   .btn-icon-compact {
     position: relative;
     width: 24px;
     height: 24px;
   }

   .btn-icon-compact::after {
     content: '';
     position: absolute;
     top: 50%;
     left: 50%;
     width: 44px;                  /* Meets WCAG 2.2 touch target requirement */
     height: 44px;
     transform: translate(-50%, -50%);
   }

2. Semantic Spacing Scale (Law of Proximity)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Define a structured spacing hierarchy using CSS custom properties to maintain
predictable spatial affinity:

.. code-block:: css

   :root {
     --space-2xs: 4px;   /* Micro-binding: Label to input, icon to text */
     --space-xs:  8px;   /* Tight grouping: Badge padding, subtitle gap */
     --space-sm: 16px;   /* Medium cluster: Input group padding */
     --space-md: 24px;   /* Separation: Between form field rows */
     --space-lg: 40px;   /* Major boundary: Between distinct card sections */
   }

   .form-field {
     display: flex;
     flex-direction: column;
     margin-bottom: var(--space-md); /* 24px gap separating consecutive fields */
   }

   .form-field > label {
     font-size: 0.875rem;
     font-weight: 600;
     margin-bottom: var(--space-2xs); /* 4px gap binding label directly to its input */
   }

3. Progressive Disclosure (Hick's Law)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Reduce cognitive overload and decision latency using semantic HTML progressive disclosure:

.. code-block:: html

   <!-- Standard progressive disclosure element -->
   <details class="advanced-filter-panel">
     <summary class="filter-toggle">
       Advanced Search Filters (3 optional parameters)
     </summary>
     <div class="filter-content">
       <div class="form-field">
         <label for="date-range">Date Range</label>
         <input type="date" id="date-range" name="date-range">
       </div>
       <div class="form-field">
         <label for="file-type">File Format</label>
         <select id="file-type" name="file-type">
           <option value="all">All Formats</option>
           <option value="pdf">PDF Documents</option>
           <option value="csv">CSV Spreadsheets</option>
         </select>
       </div>
     </div>
   </details>

4. Primary Action Isolation (Von Restorff Effect)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Establish unambiguous visual hierarchy by isolating the primary conversion action
while subduing secondary alternatives:

.. code-block:: html

   <div class="modal-action-bar">
     <!-- Secondary action: neutral ghost treatment -->
     <button type="button" class="btn-ghost">
       Cancel
     </button>

     <!-- Primary action: high-contrast isolated accent -->
     <button type="submit" class="btn-primary-isolated">
       Save and Publish Record
     </button>
   </div>

.. code-block:: css

   .modal-action-bar {
     display: flex;
     justify-content: flex-end;
     gap: var(--space-sm);
     padding-top: var(--space-md);
   }

   .btn-ghost {
     background: transparent;
     border: 1px solid var(--diagram-border, #CBD5E1);
     color: var(--diagram-text-muted, #526176);
   }

   .btn-primary-isolated {
     background-color: var(--diagram-accent, #EA580C);
     color: #FFFFFF;
     box-shadow: 0 4px 12px rgba(234, 88, 12, 0.25);
   }

5. Semantic Grouping and Chunked Navigation (Miller's Law)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Organize navigation lists and settings panels into labeled semantic regions
rather than flat lists, using consistent spacing tokens between chunks:

.. code-block:: html

   <nav class="settings-nav" aria-label="Account settings">
     <section class="settings-group" aria-labelledby="group-account">
       <h3 id="group-account" class="settings-group-title">Account</h3>
       <ul class="settings-list">
         <li><a href="#profile">Profile</a></li>
         <li><a href="#security">Security</a></li>
         <li><a href="#privacy">Privacy</a></li>
       </ul>
     </section>

     <section class="settings-group" aria-labelledby="group-preferences">
       <h3 id="group-preferences" class="settings-group-title">Preferences</h3>
       <ul class="settings-list">
         <li><a href="#notifications">Notifications</a></li>
         <li><a href="#appearance">Appearance</a></li>
       </ul>
     </section>

     <section class="settings-group" aria-labelledby="group-support">
       <h3 id="group-support" class="settings-group-title">Support</h3>
       <ul class="settings-list">
         <li><a href="#billing">Billing</a></li>
         <li><a href="#help">Help</a></li>
       </ul>
     </section>
   </nav>

.. code-block:: css

   .settings-nav {
     display: flex;
     flex-direction: column;
     gap: var(--space-sm);           /* 16px separation between semantic chunks */
   }

   .settings-group {
     padding: var(--space-sm);
     border: 1px solid var(--diagram-border, #CBD5E1);
     border-radius: 10px;
   }

   .settings-group-title {
     margin: 0 0 var(--space-xs);
     font-size: 0.75rem;
     font-weight: 700;
     letter-spacing: 0.06em;
     text-transform: uppercase;
     color: var(--diagram-text-muted, #526176);
   }

   .settings-list {
     list-style: none;
     margin: 0;
     padding: 0;
     display: flex;
     flex-direction: column;
     gap: var(--space-2xs);          /* 4px tight rhythm inside a single chunk */
   }

Interface Review Checklist
--------------------------

Before shipping an interface, verify compliance across both heuristic standards
and cognitive laws:

- [ ] **Fitts's Law**: Are primary buttons, checkboxes, and navigation tabs at least
  :math:`44\times 44\text{px}` in touch target area? Are high-frequency mobile actions
  placed within comfortable bottom thumb reach?
- [ ] **Hick's Law**: Are choices on the screen pruned to the immediate task? Are
  complex configuration sets hidden behind progressive disclosure (accordions, tabs, wizards)?
- [ ] **Jakob's Law**: Does the navigation layout match established platform patterns
  (e.g., logo top-left, cart top-right, search bar top-center, bottom navigation bar on mobile)?
- [ ] **Law of Proximity**: Are field labels visibly closer to their corresponding inputs
  than to adjacent rows? Does whitespace communicate grouping before divider lines are introduced?
- [ ] **Von Restorff Effect**: Is there exactly one visually dominant primary action per
  screen? Does the primary CTA stand out immediately over secondary options?
- [ ] **Miller's Law**: Are menus, settings panels, long forms, and formatted
  identifiers organized into labeled semantic chunks (typically 3–5 items per
  group) rather than flat, undifferentiated lists?
- [ ] **Visual Hierarchy**: Does the reading and tab order match visual importance?
- [ ] **Consistency**: Are button labels, colors, and states identical for the same action
  across the entire product?
- [ ] **Feedback**: Does every click, submission, or background operation provide immediate
  visual, auditory, or ARIA-live feedback?
- [ ] **Accessibility**: Can the interface be fully navigated via keyboard alone, at 200%
  zoom, and with sufficient color contrast in both light and dark themes?

Related Topics
--------------

- :ref:`navigation-menu-icons`: Spatial roles, recognition trade-offs, and accessible markup for navigation and menu icon patterns.
- :ref:`must-have-components-list`: Standard UI component library patterns and state design.
- :doc:`Frontend Roadmap <roadmap>`: Progressive curriculum covering design systems, CSS architecture, and React.
- :doc:`Modern CSS Fundamentals <css>`: CSS Grid, Flexbox, custom properties, and fluid responsive layouts.
- `Nielsen Norman Group UX Laws <https://lawsofux.com/>`__: Comprehensive directory of psychological heuristics for designers.
- `WCAG 2.2 Target Size Criteria <https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html>`__: Web Content Accessibility Guidelines Success Criterion 2.5.8.
