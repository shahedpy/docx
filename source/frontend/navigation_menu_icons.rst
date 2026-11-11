.. _navigation-menu-icons:

Navigation and Menu Icon Patterns
=================================

.. figure:: assets/menu-icons-spatial-placement.svg
   :alt: Annotated application shell cutaway mapping twelve menu icon patterns to four functional UI zones: global navigation and app launchers in the top bar and sidebar (Hamburger, Veggie, Fries, Bento, Chocolate), filter controls in the view toolbar (Doner, Hotdog), item-level and bar overflow actions on rows (Kebab, Meatballs), and hierarchical or layered detail controls (Stairs, Cake, Oreos).
   :align: center
   :width: 100%
   :class: topic-infographic

   Menu icons communicate distinct scopes based on shape and placement—global shell toggles, list filters, item overflow actions, and nested panels are not interchangeable.

Overview
--------

Menu and navigation icons compress secondary controls, overflow actions, view switchers, and navigation drawers into compact triggers. Although designers often group these icons under food-inspired nicknames (*Hamburger*, *Kebab*, *Meatballs*, *Bento*, *Doner*), each icon implies a different **interaction scope** and carries a different level of **user recognition** under :ref:`jakobs-law`.

Selecting the wrong icon—or using a stylized shape without an accompanying text label—forces users to guess where controls live. Match every icon to the UI zone it controls, and pair lower-recognition icons with explicit text labels.

Quick Reference Matrix
----------------------

.. list-table:: Functional classification of common menu and navigation icons
   :header-rows: 1
   :widths: 15 16 19 24 14 12
   :class: wrapped-table

   * - Icon Name
     - Common Aliases
     - Visual Form
     - Primary UI Role
     - Standalone Recognition
     - Label Guidance
   * - **Hamburger**
     - Navicon, three-bar menu
     - Three equal horizontal bars stacked vertically
     - Open global navigation drawer or mobile menu
     - High
     - Recommended on mobile (``Menu``)
   * - **Veggie**
     - Veggie burger, two-line menu
     - Two equal horizontal bars stacked vertically
     - Minimalist navigation drawer toggle in compact headers
     - Medium
     - Pair with ``Menu`` when space permits
   * - **Fries**
     - Asymmetric burger
     - Three left-aligned bars with a shorter middle bar
     - Sidebar, table-of-contents, or drawer toggle
     - Medium
     - Pair with label for clarity
   * - **Kebab**
     - Vertical dots, ``more_vert``
     - Three solid dots stacked vertically (``⋮``)
     - Contextual actions scoped to a single card or list row
     - High
     - ``aria-label`` required; text optional
   * - **Meatballs**
     - Horizontal dots, ``more_horiz``
     - Three solid dots arranged horizontally (``⋯``)
     - Secondary overflow actions in toolbars, headers, or pagination
     - High
     - ``aria-label`` required; text optional
   * - **Doner**
     - Filter list, inverted funnel
     - Three centered bars tapering wide-to-narrow downward
     - Filter lists, search scopes, or dataset tables
     - Medium
     - Pair with ``Filter`` or active count badge
   * - **Hotdog**
     - Sandwich filter bar
     - Two rounded outer bars flanking a wider center bar
     - Compact filter or secondary option popover toggle
     - Low
     - Always include a visible label
   * - **Bento**
     - 9-dot grid, app grid
     - 3×3 matrix of circular dots
     - App suite launcher, workspace switcher, or grid view toggle
     - High
     - Tooltip or ``Apps`` label helpful
   * - **Chocolate**
     - Waffle menu, 9-square grid
     - 3×3 matrix of squares
     - Module, product suite, or category block launcher
     - High
     - Tooltip or ``Apps`` label helpful
   * - **Stairs**
     - Stepped bars
     - Three staggered ascending horizontal bars
     - Multi-level navigation, nested submenus, or step progression
     - Low
     - Always include a visible label
   * - **Cake**
     - Tiered menu
     - Centered dot above three equal horizontal bars
     - Tiered, categorized, or multi-section navigation options
     - Low
     - Always include a visible label
   * - **Oreos**
     - Double sandwich stack
     - Two stacked sandwich-cookie layers
     - Multi-layer item inspector or stacked detail panels
     - Low
     - Always include a visible label

1. Global Navigation and Drawer Toggles
---------------------------------------

Bar-based navigation icons collapse primary site or application links behind a single toggle button, opening an off-canvas drawer, slide-over panel, or collapsible sidebar.

.. figure:: assets/global-drawer-menu-icons.svg
   :alt: Comparison of bar-based global navigation menu icons (Hamburger with three equal lines, Veggie two-line minimalist toggle, and Fries with a shorter middle bar) alongside their click interaction transition via aria-expanded to an open navigation drawer on mobile versus keeping primary links visible on desktop viewports.
   :align: center
   :width: 100%
   :class: topic-infographic

   Bar-based toggles conserve space on mobile viewports, but hiding top-level links behind a solo drawer icon on desktop reduces navigation discoverability.

Hamburger
~~~~~~~~~

The **Hamburger** icon consists of three parallel horizontal bars of equal length. Introduced by designer Norm Cox on the Xerox Star workstation in 1981, it is the most widely recognized icon for opening a global navigation drawer.

- **Best fit:** Mobile viewports, narrow sidebars, and secondary overflow drawers when horizontal header space is genuinely constrained.
- **Desktop caveat:** On wide screens, hiding primary links exclusively inside a hamburger drawer slows discovery and reduces engagement compared to visible inline navigation or a hybrid combo bar (visible top links plus a ``More`` menu).

Veggie (Two-Line Menu)
~~~~~~~~~~~~~~~~~~~~~~

The **Veggie** (or *Veggie Burger*) icon reduces the classic three-bar hamburger to **two equal horizontal lines**—playfully nicknamed because it omits the middle "patty" bar. It does *not* denote vegetarian themes or dietary filters.

- **Best fit:** Minimalist mobile headers, product landing pages, and editorial layouts that want lighter visual weight than three dense bars.
- **Clarity tip:** Because two horizontal bars look similar to an equals sign (``=``), pairing the icon with an accessible label and subtle ``Menu`` text improves tap confidence.

Fries
~~~~~

The **Fries** icon uses three left-aligned horizontal lines with uneven lengths (commonly top and bottom full width, with a shorter middle bar).

- **Best fit:** Collapsible workspace sidebars, document outline panels, or brand-styled drawer toggles where left alignment reinforces a left-docked panel.
- **Clarity tip:** When used alongside a primary header hamburger, clearly distinguish their targets (for example, Hamburger for global site navigation and Fries for a page-level sidebar or outline).

2. Contextual Action and Filter Icons
-------------------------------------

Unlike global navigation toggles, three-dot overflow triggers and narrowing filter bars operate inside the current view rather than switching top-level application destinations.

.. figure:: assets/contextual-overflow-and-filter-icons.svg
   :alt: Comparison of contextual overflow icons and dataset filter triggers. Vertical Kebab dots attach item-level menus to stacked rows or cards, horizontal Meatballs dots expose toolbar overflow, and Doner and Hotdog icons narrow an unfiltered dataset into a scoped subset.
   :align: center
   :width: 100%
   :class: topic-infographic

   Kebab and Meatballs reveal secondary actions scoped to an item or toolbar, whereas Doner and Hotdog narrow the visible dataset.

Kebab (Vertical Dots)
~~~~~~~~~~~~~~~~~~~~~

The **Kebab** icon (``⋮``, Material Design ``more_vert``) stacks three circular dots vertically. It opens a contextual menu of secondary actions tied to the specific object beside it—such as *Rename*, *Duplicate*, *Share*, or *Delete* on a card, table row, or list item.

- **Placement convention:** Anchor to the trailing edge (right side in LTR layouts) of individual cards, list items, or mobile app bars.

Meatballs (Horizontal Dots)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Meatballs** icon (``⋯``, Material Design ``more_horiz``) aligns three circular dots horizontally. It serves the same overflow purpose as Kebab but fits horizontal toolbars, table headers, breadcrumb truncation, and pagination ellipses without consuming vertical height.

- **Platform consistency:** Apple HIG and web toolbars favor horizontal Meatballs, while Android/Material interfaces favor vertical Kebab on list items. Choose one orientation per UI pattern across your application so users do not guess why two dot buttons look different.

Doner
~~~~~

The **Doner** icon arranges three centered horizontal bars that taper from widest at the top to narrowest at the bottom, forming an inverted funnel silhouette.

- **Best fit:** Filtering lists, tables, search results, or global views (matching Material's ``filter_list`` icon).
- **Feedback practice:** Show an active badge or counter (such as ``Filters (3)``) when filters are applied so users recognize why items are hidden.

Hotdog
~~~~~~

The **Hotdog** icon places a wider horizontal bar between two shorter, rounded outer bars. Designers occasionally use it as a compact filter bar or secondary option popover trigger.

- **Label requirement:** Because users do not reliably distinguish a standalone Hotdog shape from decorative dividers or stylized burger icons, always attach a visible label such as ``Filters`` or ``Options``.

3. App Launchers, Grids, and Layered Menus
------------------------------------------

Grid matrices switch across applications or layout modes, while stacked geometric icons visually hint at hierarchy, tiers, or layered detail panels.

.. figure:: assets/grid-and-layered-menu-icons.svg
   :alt: Comparison of 3x3 grid switcher icons (Bento dots and Chocolate or Waffle squares opening an app launcher popover) and stylized hierarchical or layered icons (Stairs, Cake, and Oreos), paired with a Jakob's Law recognition spectrum showing which icons work standalone versus which require visible text labels.
   :align: center
   :width: 100%
   :class: topic-infographic

   3×3 grid icons reliably signal app suites or grid layouts; stylized tiered and stacked icons belong on the right side of the recognition spectrum and require explicit labels.

Bento and Chocolate (Waffle)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Both **Bento** (a 3×3 matrix of nine circles) and **Chocolate** (a 3×3 matrix of nine squares, widely known as the **Waffle** menu) represent structured collections of modules, workspaces, or layout tiles:

- **Bento (9 circles):** Popularized as an application launcher (such as Google Workspace's app grid) or a toggle switching between list view and dashboard/grid view.
- **Chocolate / Waffle (9 squares):** Popularized as a multi-product suite launcher (such as Microsoft 365's waffle) or category/block picker in modular editors.
- **Design distinction:** Use one 3×3 grid style per product—do not mix circular Bento and square Chocolate icons on the same header unless they perform clearly distinct roles (for example, app launcher in the global header vs. card-grid view toggle inside a page toolbar).

Stairs, Cake, and Oreos
~~~~~~~~~~~~~~~~~~~~~~~

These stylized menu icons communicate structural metaphors rather than universal web standards:

- **Stairs:** Three staggered, ascending horizontal bars indicating multi-level progression, step navigation, or nested hierarchy.
- **Cake:** A centered dot over three equal horizontal bars suggesting tiered sections, categorized menus, or grouped options.
- **Oreos:** Two stacked sandwich-like layers indicating a single record with multiple layers, nested sub-panels, or expandable details.

Because first-time users rarely recognize *Stairs*, *Cake*, or *Oreos* on sight alone, never render them as unlabeled icon-only buttons. Combine them with concise visible text (such as ``Levels``, ``Categories``, or ``Layers``).

Accessibility and Frontend Implementation
-----------------------------------------

An icon communicates visually, but keyboard users, screen readers, and touch devices rely on semantic HTML, ARIA state attributes, and adequate hitboxes.

1. Use Native Buttons and Descriptive Labels
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Always place menu icons inside a native ``<button type="button">`` element rather than a clickable ``<div>`` or ``<span>``. Mark decorative inline SVGs with ``aria-hidden="true"`` and expose state via ``aria-expanded`` and ``aria-controls``:

.. code-block:: html

   <!-- Global navigation drawer toggle (Hamburger) -->
   <button
     type="button"
     class="menu-toggle"
     aria-label="Open navigation menu"
     aria-expanded="false"
     aria-controls="primary-drawer">
     <svg class="menu-icon" width="24" height="24" viewBox="0 0 24 24"
          fill="none" stroke="currentColor" stroke-width="2"
          stroke-linecap="round" aria-hidden="true">
       <line x1="4" y1="7" x2="20" y2="7" />
       <line x1="4" y1="12" x2="20" y2="12" />
       <line x1="4" y1="17" x2="20" y2="17" />
     </svg>
     <span class="menu-toggle__label">Menu</span>
   </button>

   <!-- Item-level contextual overflow button (Kebab) -->
   <button
     type="button"
     class="icon-btn"
     aria-label="More actions for API Gateway Config"
     aria-haspopup="menu"
     aria-expanded="false"
     aria-controls="row-menu-42">
     <svg width="24" height="24" viewBox="0 0 24 24"
          fill="currentColor" aria-hidden="true">
       <circle cx="12" cy="6" r="1.75" />
       <circle cx="12" cy="12" r="1.75" />
       <circle cx="12" cy="18" r="1.75" />
     </svg>
   </button>

2. Enforce Accessible Touch Targets and Reduced Motion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Per :ref:`fitts-law` and WCAG 2.2 Target Size requirements, keep interactive hitboxes at least :math:`44 \times 44\text{px}` even when the drawn icon is :math:`20\text{px}` wide, and provide clear focus rings and reduced-motion fallbacks:

.. code-block:: css

   .menu-toggle,
   .icon-btn {
     display: inline-flex;
     align-items: center;
     justify-content: center;
     gap: 0.5rem;
     min-width: 44px;
     min-height: 44px;
     padding: 0.5rem 0.75rem;
     border: 1px solid transparent;
     border-radius: 0.5rem;
     background: transparent;
     color: inherit;
     cursor: pointer;
   }

   .menu-toggle:focus-visible,
   .icon-btn:focus-visible {
     outline: 2px solid currentColor;
     outline-offset: 2px;
   }

   .menu-icon line {
     transition: transform 0.2s ease, opacity 0.15s ease;
     transform-origin: center;
   }

   @media (prefers-reduced-motion: reduce) {
     .menu-icon line {
       transition: none;
     }
   }

Icon Selection Checklist
------------------------

Before finalizing navigation or menu triggers in an interface, confirm:

- [ ] **Scope separation:** Are global drawers (*Hamburger*/*Veggie*/*Fries*), app switchers (*Bento*/*Chocolate*), filters (*Doner*/*Hotdog*), and item actions (*Kebab*/*Meatballs*) visually distinct?
- [ ] **Desktop discoverability:** On wide viewports, are top-level links visible inline instead of hidden solely behind a drawer icon?
- [ ] **Label clarity:** Do low-recognition or context-dependent icons (*Hotdog*, *Stairs*, *Cake*, *Oreos*, *Fries*) include visible text labels?
- [ ] **Orientation consistency:** Does the interface standardize either vertical *Kebab* or horizontal *Meatballs* consistently for matching surface types?
- [ ] **Touch & keyboard accessibility:** Do all icon triggers use native ``<button>`` elements with :math:`\ge 44 \times 44\text{px}` targets, visible focus outlines, ``aria-expanded``, and ``aria-label``?

Related Topics
--------------

- :ref:`ui-ux-principles`: Fitts's Law target sizing, Jakob's Law mental models, Hick's Law progressive disclosure, and Miller's Law chunking.
- :ref:`must-have-components-list`: Application UI component catalog covering headers, sidebars, menus, dropdowns, and buttons.
- :doc:`Semantic HTML <html>`: ``<nav>``, ``<button>``, and ``<menu>`` structural markup.
- :doc:`Modern CSS Fundamentals <css>`: Responsive header layouts, Flexbox alignment, and sticky navigation bars.
- :doc:`Frontend Development Roadmap <roadmap>`: Progressive frontend accessibility, layout, and component engineering milestones.
