Angular
=======

Overview
--------

Angular is a comprehensive, enterprise-ready web application framework built on TypeScript.
Modern Angular introduces a reactive renaissance centered on fine-grained reactivity with
Signals, standalone component architectures, built-in control flow syntax, non-destructive hydration,
and a streamlined zoneless runtime.


Project Setup
-------------

Create a new Angular project using the official Angular CLI:

.. code-block:: bash

   # Scaffold a new Angular application
   npx @angular/cli new my-app

   # Start the local development server with hot reload
   cd my-app
   ng serve


Why Angular in 2026?
--------------------

- **Enterprise Ready**: Backed and maintained by Google, battle-tested at large enterprise scale with strict TypeScript end-to-end.
- **Full Framework**: Comprehensive, cohesive toolkit covering routing, forms, HTTP client, server-side rendering, and internationalization (i18n) out of the box without decision fatigue.
- **Modern Developer Experience (DX)**: Declarative template control flow, standalone components by default, deferrable views, and reactivity without RxJS boilerplate for standard state.
- **Active Community & Ecosystem**: 1M+ active developers, regular releases, and automated codebase migrations via ``ng update``.


Core Modern Features
--------------------

Signals API
~~~~~~~~~~~

Signals provide a reactive primitive built directly into the Angular core. They offer fine-grained,
synchronous reactivity, eliminating the need to re-render entire component trees or rely strictly
on Zone.js for dirty checking.

Key Benefits:

- **Fine-grained Reactivity**: Views update specifically where the signal is read rather than checking every bound property across components.
- **Zone.js Independence**: Paves the way for fully zoneless Angular applications with faster execution and cleaner stack traces.
- **Better Performance**: Predictable change propagation without scheduling full-app digest cycles.
- **Reactivity Without Complexity**: Simple getter-style syntax (``count()``) that removes complex subscription lifecycle management.

.. code-block:: typescript

   import { Component, signal, computed, effect } from '@angular/core';

   @Component({
     selector: 'app-counter',
     standalone: true,
     template: `
       <button (click)="increment()">Count: {{ count() }}</button>
       <p>Doubled: {{ doubled() }}</p>
     `,
   })
   export class CounterComponent {
     // Writable signal
     count = signal(0);

     // Computed signal (derives value reactively)
     doubled = computed(() => this.count() * 2);

     constructor() {
       // Effect executes whenever dependent signals change
       effect(() => {
         console.log(`Current: ${this.count()}, Doubled: ${this.doubled()}`);
       });
     }

     increment() {
       this.count.update(n => n + 1);
     }
   }


Standalone Components
~~~~~~~~~~~~~~~~~~~~~

Modern Angular removes the requirement for ``NgModule`` classes. Components, directives, and pipes
are standalone by default, declaring their imported dependencies directly inside the component decorator.

Key Benefits:

- **Simpler Architecture**: Direct component-to-component imports reduce indirection and boilerplate.
- **Better Tree-Shaking**: Bundlers can eliminate unused directives, pipes, and UI modules with precision.
- **Faster Builds**: Flatter dependency graphs accelerate incremental compilation.

Comparison:

.. code-block:: typescript

   // Before (Legacy NgModule Approach)
   @NgModule({
     declarations: [AppComponent],
     imports: [BrowserModule],
     bootstrap: [AppComponent],
   })
   export class AppModule {}

   // After (Modern Standalone Component)
   @Component({
     selector: 'app-root',
     standalone: true,
     imports: [CommonModule],
     template: `<h1>Hello!</h1>`,
   })
   export class AppComponent {}


Built-in Control Flow Syntax
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Angular features native template control flow blocks (``@if``, ``@for``, ``@switch``) that replace legacy
structural directives (``*ngIf``, ``*ngFor``, ``*ngSwitch``). The new syntax is faster to parse,
requires no directive imports, and supports type narrowing and empty fallback blocks.

.. code-block:: text

   <!-- Conditional Rendering -->
   @if (user.isLoggedIn) {
     <app-dashboard [user]="user" />
   } @else if (user.isPending) {
     <app-spinner />
   } @else {
     <app-login />
   }

   <!-- Looping with mandatory track expression -->
   @for (item of items; track item.id) {
     <div class="card">{{ item.title }}</div>
   } @empty {
     <p class="empty-state">No items found.</p>
   }

   <!-- Switch Statements -->
   @switch (status) {
     @case ('active') { <span class="badge active">Active</span> }
     @case ('paused') { <span class="badge paused">Paused</span> }
     @default { <span class="badge">Unknown</span> }
   }


Deferrable Views (``@defer``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deferrable views allow developers to lazy-load template sections and their transitive dependencies
declaratively. Dependencies inside a ``@defer`` block are packaged into separate JavaScript chunks
and downloaded only when specified trigger conditions are satisfied.

.. code-block:: text

   @defer (on viewport) {
     <app-heavy-analytics-chart [data]="metrics" />
   } @placeholder (minimum 300ms) {
     <div class="chart-placeholder">Chart will render when visible...</div>
   } @loading (after 100ms; minimum 500ms) {
     <app-skeleton-loader />
   } @error {
     <div class="error-message">Failed to load chart component.</div>
   }

Common Triggers:

- ``on viewport``: Triggers when the placeholder enters the viewport via IntersectionObserver.
- ``on idle``: Triggers when the browser reaches an idle state.
- ``on interaction``: Triggers on click, focus, or keyboard events.
- ``on hover``: Triggers when mouse hovers over the placeholder.
- ``on timer(duration)``: Triggers after a specified duration (e.g., ``5s``).
- ``when condition``: Triggers when an explicit boolean or signal condition evaluates to true.


Hydration & Server-Side Rendering
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Angular provides full-application non-destructive hydration for Server-Side Rendering (SSR).
Rather than destroying and rebuilding DOM nodes received from the server, Angular reuses existing
DOM structures and connects event listeners and signal state seamlessly.

Key Benefits:

- **No Content Flickering**: Preserves server-rendered layout and user focus during hydration.
- **Faster Time-to-Interactive (TTI)**: Reduces CPU work needed to re-evaluate and re-render the page on the client.
- **Enhanced SEO & Web Vitals**: Dramatically improves Largest Contentful Paint (LCP) and Cumulative Layout Shift (CLS).


Performance Benchmarks
----------------------

The combination of standalone architecture, hydration, and fine-grained reactivity yields substantial
performance improvements:

.. list-table::
   :widths: 30 70
   :header-rows: 1

   * - Metric
     - Details
   * - **40% Faster Initial Load**
     - Full application non-destructive hydration retains server-rendered HTML and minimizes client rendering overhead.
   * - **3x Better Change Detection**
     - Fine-grained Signals notify dependent views directly instead of traversing the entire component tree with Zone.js.
   * - **60% Smaller Bundle Size**
     - Standalone components enable aggressive dead-code elimination and modular tree-shaking across build tools.


Roadmap (2025–2026)
-------------------

The Angular roadmap advances the modern development paradigm with dedicated focus on zoneless execution,
native async handling, and tooling:

.. list-table::
   :widths: 20 30 50
   :header-rows: 1

   * - Timeline
     - Feature
     - Impact
   * - **Q2 2025**
     - **Signals-based Forms**
     - Reimagined form validation and control values powered directly by native Signals.
   * - **Q3 2025**
     - **Resource API**
     - Built-in asynchronous data fetching primitive (``resource`` / ``rxResource``) integrated with Signals and loaders.
   * - **Q4 2025**
     - **Angular DevTools v2**
     - Next-generation debugging extension featuring signal graph inspection, hydration debugging, and performance profiling.
   * - **2026**
     - **Full Zoneless Angular**
     - Optional Zone.js runtime out of the box, offering cleaner call stacks, smaller runtime footprint, and higher throughput.


UI Component Libraries
----------------------

.. figure:: assets/angular-topic-map.svg
   :alt: An Angular component surface is annotated with Material, PrimeNG, NG-ZORRO, and Spartan/UI
         choices. A comparison matrix states their design approach. They are alternatives for a
         primary UI library rather than stages in a render pipeline.
   :align: center
   :width: 100%
   :class: topic-infographic

   Compare design language, component coverage, and customization.

Angular Material
~~~~~~~~~~~~~~~~

Angular Material is the official UI component library maintained by the Angular team.
It implements Google's Material Design specification and provides a comprehensive set
of reusable, accessible, and production-ready UI components.

Key Features:

- Official Angular support
- Material Design system
- Strong accessibility (ARIA) compliance
- Theming support (custom palettes, dark/light mode)
- Well-documented and actively maintained

Website:
https://material.angular.io/


PrimeNG
~~~~~~~

PrimeNG is a rich UI component library for Angular offering a wide range of
advanced components beyond basic UI controls.

Key Features:

- 90+ UI components
- Advanced data components (DataTable, TreeTable, Charts)
- Built-in themes
- Enterprise-ready components
- Extensive customization options

Website:
https://primeng.org/


ng-zorro-antd
~~~~~~~~~~~~~

ng-zorro-antd is an Angular implementation of Ant Design, a design system
commonly used in enterprise applications.

Key Features:

- Ant Design specification
- Enterprise-focused UI components
- Internationalization (i18n) support
- Clean and modern design language
- Strong TypeScript support

Website:
https://ng.ant.design/


Spartan/UI
~~~~~~~~~~

Spartan/UI is a lightweight, unstyled, and flexible UI component system
for Angular, inspired by headless UI approaches.

Key Features:

- Utility-first styling approach
- Highly customizable components
- Minimal design constraints
- Designed to integrate well with Tailwind CSS
- Focus on composability and flexibility

Website:
https://www.spartan-ui.dev/
