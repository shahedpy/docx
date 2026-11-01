Angular
=======

Overview
--------

Angular is a comprehensive, enterprise-ready web application framework built on TypeScript.
Modern Angular introduces fine-grained reactivity with Signals, standalone component architecture,
built-in template control flow, non-destructive hydration, and zoneless change detection.


Project Setup
-------------

Create a new Angular project using the official Angular CLI:

.. code-block:: bash

   # Scaffold a new Angular application
   npx @angular/cli new my-app

   # Start the local development server with hot reload
   cd my-app
   npm start


.. _why-angular-in-2026:

Framework Capabilities
----------------------

- **Enterprise Ready**: Backed and maintained by Google, battle-tested across mission-critical systems at massive scale with end-to-end strict TypeScript support.
- **Full Framework Toolkit**: Cohesive, integrated solutions for routing, reactive and template-driven forms, typed HTTP client with interceptors, server-side rendering, and internationalization (i18n)—eliminating third-party glue code and decision fatigue.
- **Modern Developer Experience (DX)**: Built-in declarative control flow (``@if``, ``@for``), standalone components by default, deferrable views (``@defer``), and fine-grained reactive Signals without RxJS subscription boilerplate.
- **Active Community & Automated Tooling**: Over 1 million active developers globally, predictable 6-month release cadences, and automated AST-based codebase migrations via ``ng update``.


Core Modern Features
--------------------

.. figure:: assets/angular-modern-architecture.svg
   :alt: Modern Angular reactive architecture showing Signals (writable, computed, effect), standalone components with declarative control flow and deferrable views, zoneless direct DOM updates, and full-application hydration.
   :align: center
   :width: 100%
   :class: topic-infographic

   Modern Angular combines fine-grained Signals reactivity, standalone components, and non-destructive hydration.

Signals API
~~~~~~~~~~~

Signals provide a reactive primitive built directly into the Angular core. They offer fine-grained,
synchronous reactivity, eliminating the need to re-render entire component trees or rely on
Zone.js for dirty checking.

Core Primitives:

- **Writable Signal (``signal()``)**: Holds a mutable value that notifies consumers when updated.
- **Computed Signal (``computed()``)**: Derives a memoized value synchronously from other signals; re-evaluates only when tracked dependencies change.
- **Effect (``effect()``)**: Executes a reactive side effect whenever any tracked signal dependency emits a new value.

.. code-block:: typescript

   import { signal, computed, effect } from '@angular/core';

   // Writable signal holds reactive state
   const count = signal(0);

   // Computed signal derives state synchronously and memoizes the result
   const doubled = computed(() => count() * 2);

   // Effect runs automatically when any tracked signal dependency changes
   effect(() => {
     console.log(`Current count: ${count()}, Doubled: ${doubled()}`);
   });

   // Updating the signal triggers dependent computed signals and effects
   count.set(1);

   // Update relative to previous value
   count.update(n => n + 1);

Key Advantages:

- **Fine-Grained Reactivity**: Views and consumers update specifically where the signal is read rather than dirty-checking every bound property across components.
- **Zoneless Change Detection**: Signals provide explicit dependency tracking, enabling applications to run without Zone.js monkey-patching browser async APIs.
- **Predictable Performance**: Synchronous, glitch-free propagation without scheduling full-app digest cycles.
- **Ergonomic Simplicity**: Native getter syntax (``count()``) eliminates RxJS subscription lifecycle management, memory leak risks, and unsubscription boilerplate for local state.

Signals in Components:

Reading a signal inside a component template automatically registers that component expression as a consumer:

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
- **Better Tree-Shaking**: Bundlers (esbuild/Vite) can eliminate unused directives, pipes, and UI modules with precision.
- **Faster Builds**: Flatter dependency graphs accelerate incremental compilation and hot module replacement (HMR).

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
- **Core Web Vitals**: Minimizes Cumulative Layout Shift (CLS) and improves Largest Contentful Paint (LCP) by reusing server-rendered DOM.


.. _performance-benchmarks:

Performance Characteristics & Benchmarks
----------------------------------------

The combination of standalone architecture, hydration, and fine-grained reactivity yields substantial
performance improvements:

.. list-table::
   :widths: 25 35 40
   :header-rows: 1

   * - Metric Target
     - Underlying Mechanism
     - Engineering Details
   * - **Up to 40% Faster Initial Load**
     - Full-application non-destructive hydration
     - Reuses server-rendered DOM nodes rather than destroying and re-rendering on client bootstrap; significantly lowers Time-to-Interactive (TTI) and Largest Contentful Paint (LCP).
   * - **Up to 3x Faster Change Detection**
     - Fine-grained Signals & Zoneless runtime
     - Direct dirty-target notification updates only affected DOM nodes without walking entire component subtrees or relying on global Zone.js digest cycles.
   * - **Up to 60% Reduced Baseline Bundle Size**
     - Modular standalone component architecture
     - Eliminates monolithic ``NgModule`` references, allowing build toolchain bundlers (esbuild/Vite) to aggressively tree-shake unused framework features and UI modules.

.. note::

   Reported metrics reflect benchmarks across representative production applications and official
   Angular framework evaluations. Real-world gains vary by application architecture, route complexity,
   and third-party dependencies. Measure a representative production build before attributing
   improvements to signals, standalone components, or hydration. Record bundle size, rendering
   work, and Core Web Vitals with the same device, network, route, and dataset.


.. _roadmap-20252026:

Version Compatibility
---------------------

Check ``ng version`` and the installed major release before adopting an API.
Use Angular's version compatibility table for Node.js, TypeScript, and RxJS
requirements. Consult the official roadmap for current feature status rather
than treating projected dates as release guarantees.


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


References
----------

- `Angular signals <https://angular.dev/guide/signals>`__
- `Zoneless change detection <https://angular.dev/guide/zoneless>`__
- `Hydration <https://angular.dev/guide/hydration>`__
- `Version compatibility <https://angular.dev/reference/versions>`__
- `Official roadmap <https://angular.dev/roadmap>`__
