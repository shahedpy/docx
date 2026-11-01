CSS Fundamentals
================

CSS controls how an HTML document is presented. Learn the structure and
meaning of elements in :doc:`HTML <html>` first; then use CSS for spacing,
layout, color, and responsive behavior.

Connect CSS to HTML
-------------------

Place a stylesheet link in the document's ``head`` and use a class to style a
group of elements:

.. code-block:: html

   <!doctype html>
   <html lang="en">
     <head>
       <title>Orders</title>
       <link rel="stylesheet" href="styles.css">
     </head>
     <body>
       <main class="page">
         <h1>Orders</h1>
         <p>Review recent orders.</p>
       </main>
     </body>
   </html>

.. code-block:: css

   .page {
     max-width: 48rem;
     margin-inline: auto;
     padding: 1rem;
   }

   .page h1 {
     color: #1f2937;
   }

The first rule selects elements with the ``page`` class. The second selects
an ``h1`` inside that element. Prefer a reusable class over styling every
element with a broad selector when only one part of the interface needs the
rule.

Understand the cascade and box model
------------------------------------

Multiple rules can match the same element. The cascade considers origin,
importance, selector specificity, and source order. When two ordinary rules
have equal specificity, the later one wins. Inspect the browser's computed
styles to see which rule supplied a property.

Every element is laid out as content surrounded by padding, border, and
margin. Set ``box-sizing: border-box`` so declared width includes padding and
border; margins remain outside that width:

.. code-block:: css

   *, *::before, *::after {
     box-sizing: border-box;
   }

Use layout tools for layout
---------------------------

Use Flexbox for a row or column of items and Grid when rows and columns must
work together:

.. code-block:: css

   .actions {
     display: flex;
     flex-wrap: wrap;
     gap: 0.75rem;
   }

   .cards {
     display: grid;
     grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
     gap: 1rem;
   }

Use a media query when the layout needs a deliberate change at a narrower
viewport:

.. code-block:: css

   @media (max-width: 40rem) {
     .actions {
       flex-direction: column;
     }
   }

Positioning schemes
-------------------

CSS positioning controls an element's placement relative to the document flow
or its containing block:

* ``static``: Default in-flow placement; offset properties (``top``, ``right``,
  ``bottom``, ``left``) and ``z-index`` have no effect.
* ``relative``: Offset relative to its normal position in document flow; preserves
  its original space. Creates a positioning context for absolute children.
* ``absolute``: Removed from normal flow and positioned relative to its nearest
  positioned ancestor (any ancestor whose ``position`` is not ``static``).
* ``fixed``: Removed from normal flow and positioned relative to the viewport;
  remains pinned in place during scrolling.
* ``sticky``: In-flow until a scroll threshold is crossed, then behaves like fixed
  within its parent container bounds.

.. code-block:: css

   /* Sticky navigation bar */
   .site-header {
     position: sticky;
     top: 0;
     z-index: 100;
     background-color: #ffffff;
   }

   /* Relative container with absolutely positioned badge */
   .product-card {
     position: relative;
   }

   .product-badge {
     position: absolute;
     top: 0.75rem;
     right: 0.75rem;
   }

Transitions and animations
--------------------------

Use transitions for smooth state shifts (such as hover and focus states) and
keyframes for multi-step or autonomous animations:

.. code-block:: css

   /* Smooth state transition */
   .button {
     background-color: #2563eb;
     transition: background-color 0.2s ease, transform 0.15s ease;
   }

   .button:hover {
     background-color: #1d4ed8;
     transform: translateY(-2px);
   }

   /* Keyframe pulse animation */
   @keyframes pulse {
     0%, 100% {
       opacity: 1;
     }
     50% {
       opacity: 0.5;
     }
   }

   .loading-indicator {
     animation: pulse 1.5s cubic-bezier(0.4, 0, 0.6, 1) infinite;
   }

Always respect user preferences for reduced motion:

.. code-block:: css

   @media (prefers-reduced-motion: reduce) {
     *, *::before, *::after {
       animation-duration: 0.01ms !important;
       animation-iteration-count: 1 !important;
       transition-duration: 0.01ms !important;
     }
   }

Verification
------------

Open the page in a browser at narrow and wide widths. Check that text wraps,
controls remain usable, and no element causes horizontal scrolling. Keep
semantic HTML and visible keyboard focus; presentation should not remove the
meaning or usability of the document. For the complete learning progression, see
the :doc:`Frontend Development Roadmap <roadmap>`. Continue with :doc:`JavaScript
<javascript>` for behavior and :doc:`UI/UX principles <ui_ux_principles>`
for interface review.
