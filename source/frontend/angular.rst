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


Angular Development Learning Path
---------------------------------

Build up from browser and language fundamentals to a tested, deployable
application. Work through these topics in order; the later sections in this page
expand each step with concepts and practical guidance.

#. :ref:`angular-foundations`: HTML, CSS, JavaScript, Node.js, and the Angular CLI.
#. :ref:`angular-typescript`: types, interfaces, classes, generics, and utility types.
#. :ref:`angular-basics-topic`: templates, components, metadata, and data binding.
#. :ref:`angular-components`: inputs, outputs, lifecycle hooks, and component queries.
#. :ref:`angular-directives-pipes`: template control flow, reusable behavior, and formatting.
#. :ref:`angular-routing-topic`: routes, parameters, lazy loading, and navigation guards.
#. :ref:`angular-services-di`: reusable services, providers, and dependency injection.
#. :ref:`angular-http`: typed HTTP requests, error handling, and interceptors.
#. :ref:`angular-forms`: template-driven and reactive forms with validation.
#. :ref:`angular-state`: local, shared, and application-wide state.
#. :ref:`angular-rxjs`: observable streams and their relationship to Signals.
#. :ref:`angular-performance`: measurement, loading strategy, and runtime optimization.
#. :ref:`angular-testing`: unit, component, and end-to-end testing.
#. :ref:`angular-deployment`: production builds, hosting, and release automation.


.. _angular-foundations:

Web and JavaScript Foundations
------------------------------

Angular applications run in the browser, so familiarity with the web platform
helps explain the framework's abstractions. Review semantic HTML, accessible
forms, CSS layout and responsive rules, JavaScript modules, classes, promises,
async/await, events, and browser developer tools. Use the canonical guides for
:doc:`HTML <html>`, :doc:`CSS <css>`, and :doc:`JavaScript <javascript>` rather
than learning those subjects only through Angular examples.

Install a supported Node.js version and package manager, then check the toolchain
and generated project before adopting APIs from a tutorial:

.. code-block:: bash

   node --version
   npm --version
   npx ng version

Use the :doc:`Git guide <../git/index>` to track changes. Commit small working
increments so that framework upgrades and refactors remain easy to review.


.. _angular-typescript:

TypeScript Fundamentals
-----------------------

TypeScript checks many mistakes before code reaches the browser. Learn everyday
types, union types and narrowing, object types, interfaces, classes and
inheritance, modules, generics, and utility types such as ``Pick`` and
``Partial``. Learn how enums work, and compare them with literal unions for
representing a closed set of states. Understand that types are erased during
JavaScript emission: a type annotation does not validate JSON received from an
API at runtime.

Use a type for a data contract and a generic when an operation should preserve
the relationship between its input and output types:

.. code-block:: typescript

   interface Product {
     id: number;
     name: string;
     price: number;
   }

   type LoadState<T> =
     | { status: 'loading' }
     | { status: 'loaded'; value: T }
     | { status: 'error'; message: string };

   type ProductPreview = Pick<Product, 'id' | 'name'>;

   const selectedProduct: ProductPreview | undefined = undefined;
   const productState: LoadState<Product[]> = { status: 'loading' };

Prefer narrow, explicit types at application boundaries. Use ``unknown`` for
untrusted values until they have been checked, and avoid using ``any`` to silence
type errors across an entire data flow.


.. _angular-basics-topic:

Angular Basics
--------------

Angular composes an application from components. A component combines a TypeScript
class, a template, styles, and metadata such as its selector and imports. The
template expresses the view; the class owns the state and actions needed by that
view. Use the Angular CLI to generate and serve a project, and use its generators
to keep files and configuration consistent:

.. code-block:: bash

   npx @angular/cli new catalog
   cd catalog
   ng generate component products/product-list
   ng serve

Learn the main template binding forms:

* **Interpolation** (``{{ product.name }}``) renders a value as text.
* **Property binding** (``[disabled]="saving()"``) sets a DOM or component input.
* **Event binding** (``(click)="save()"``) handles a DOM or component event.
* **Two-way binding** (``[(ngModel)]="name"``) combines a value binding with
  an update event where that form approach is appropriate.

Practice by rendering a typed list, showing an empty state, and adding a button
that changes the selected item. Keep browser and network operations in services
or explicit event handlers rather than putting complex logic in template
expressions.


.. _angular-components:

Components, Lifecycle, and Communication
-----------------------------------------

Use components to define cohesive pieces of interface with clear inputs and
outputs. ``@Input()`` and ``@Output()`` are established APIs; current Angular
also provides signal-based ``input()`` and ``output()`` APIs. Choose one style
consistently within a codebase, and avoid making a child component reach into a
parent's implementation details.

Lifecycle hooks provide specific points in a component's lifetime:

* ``ngOnChanges`` responds to changed inputs, including their initial values.
* ``ngOnInit`` runs once after initial input values have been set.
* ``ngAfterViewInit`` runs after the component view and its view queries exist.
* ``ngOnDestroy`` is a place for cleanup when the component is removed.

Use ``ViewChild`` when a component needs a reference to an item in its own view,
and ``ContentChild`` for projected content. Prefer data and event bindings for
component communication; use queries for focused cases such as coordinating a
child widget, not as a replacement for an explicit component contract. Avoid
direct DOM manipulation when a template binding or directive can express the
behavior.


.. _angular-directives-pipes:

Directives and Pipes
--------------------

Directives attach reusable behavior to an element. Angular's built-in template
control flow (``@if``, ``@for``, and ``@switch``) handles conditional and repeated
content. Use an attribute directive when behavior belongs on an existing
element, such as a shared interaction or accessibility behavior. A component is
the better fit when the feature owns its own template.
Existing applications may still use the structural directive syntax
``*ngIf``, ``*ngFor``, and ``*ngSwitch``; recognize it when maintaining older
templates.

Pipes transform values for display. Built-in pipes such as ``date``,
``currency``, and ``percent`` keep formatting declarative. Custom pipes are
useful for small, reusable transformations; keep expensive business logic out of
templates. Pure pipes recalculate when their input value or object reference
changes, so replace mutated arrays or objects when relying on reference-based
updates.


.. _angular-routing-topic:

Angular Routing
---------------

The Angular Router maps URLs to views without a full document reload. Learn route
configuration, ``RouterOutlet``, ``RouterLink``, nested routes, route and query
parameters, and programmatic navigation. Standalone applications provide a
``Routes`` array with ``provideRouter``; NgModule-based applications use
``RouterModule``. Lazy-load a feature when its code does not need to be part of
the initial bundle.

Guards such as ``CanActivate``, ``CanActivateChild``, ``CanDeactivate``, and
``CanMatch`` can shape navigation, for example by redirecting a user who lacks
a local session. They are a user-experience mechanism, not an authorization
boundary: enforce authentication and permissions in the backend as well.
Configure the server or static host to return the application entry point for
client-side routes, or direct refreshes on nested URLs may return a 404.

For an initial exercise, add list and detail routes to the catalog project,
read the selected product ID from the route, and provide a not-found route.


.. _angular-services-di:

Services and Dependency Injection
----------------------------------

Move reusable logic and data access out of components into services. Angular's
dependency injection system creates and supplies dependencies through
providers; provider scope controls where an instance is shared. ``providedIn:
'root'`` is a common application-wide default, while route or component
providers can scope an instance to a feature.

.. code-block:: typescript

   import { Injectable, inject } from '@angular/core';
   import { HttpClient } from '@angular/common/http';

   @Injectable({ providedIn: 'root' })
   export class ProductService {
     private readonly http = inject(HttpClient);

     list() {
       return this.http.get<Product[]>('/api/products');
     }
   }

Use ``InjectionToken`` when a dependency is a configuration value or an
interface that has no runtime JavaScript representation. Keep services focused
so they can be replaced with test doubles and reused without depending on a
particular screen.


.. _angular-http:

HTTP Client
-----------

Use ``HttpClient`` for requests to backend APIs. Configure it with
``provideHttpClient()`` in the application's providers, then inject it into a
service. Its methods return RxJS Observables; subscribe through the template's
``AsyncPipe`` or compose the stream in a service or component.

.. code-block:: typescript

   import { ApplicationConfig } from '@angular/core';
   import { provideHttpClient } from '@angular/common/http';

   export const appConfig: ApplicationConfig = {
     providers: [provideHttpClient()],
   };

In the service's ``list()`` method, compose the request with error handling:

.. code-block:: typescript

   import { catchError, throwError } from 'rxjs';

   // Method inside ProductService
   list() {
     return this.http.get<Product[]>('/api/products').pipe(
       catchError((error: unknown) => {
         console.error('Could not load products', error);
         return throwError(() => error);
       }),
     );
   }

The generic response type helps callers use the expected shape, but it does not
check the server's JSON at runtime. Validate untrusted payloads when the
application needs runtime guarantees. Model loading, empty, success, and error
states in the UI. Functional interceptors are useful for cross-cutting behavior
such as request IDs, logging, and attaching a token intended for that API;
never place private credentials in browser code.

Learn the request methods used by common API operations: ``GET`` reads,
``POST`` creates or submits, ``PUT`` replaces, ``PATCH`` partially updates,
and ``DELETE`` removes a resource. The server contract determines the exact
semantics and response for each endpoint.


.. _angular-forms:

Forms and Validation
--------------------

Angular supports template-driven forms and reactive forms. Template-driven forms
fit small forms with simple rules. Reactive forms define an explicit form model
in TypeScript and are easier to compose, test, and scale for complex workflows.
Some newer Angular releases also document Signal Forms; check its availability
and support status for the version used by the project. Learn control state,
built-in and custom validators, accessible error messages, submission state,
and how to prevent duplicate submissions.

Validate data in both the client and the server. Client validation gives users
quick feedback; server-side validation remains authoritative because browser
code can be changed or bypassed. For a registration form exercise, include
required fields, email format, password rules, pending submission feedback, and
server error handling.


.. _angular-state:

State Management
----------------

Start with state local to a component. Share state through inputs and outputs
when the relationship is parent-to-child, and through a service when unrelated
parts of an application need the same source of truth. Angular Signals work
well for synchronous values and derived UI state. RxJS is useful for streams of
asynchronous events and operations; applications can interoperate between the
two.

Libraries such as NgRx Store and Effects add explicit actions, reducers, and
side-effect handling. Consider them when the application has state shared across
many features, complex update rules, or a need for standardized debugging and
effects. A library adds concepts and files, so keep simple state in a component
or service until those costs solve a real problem.


.. _angular-rxjs:

RxJS and Reactive Programming
-----------------------------

An Observable represents a sequence of values that can arrive over time. Learn
how to compose streams with operators instead of nesting subscriptions:

* ``map`` transforms each emitted value; ``filter`` keeps matching values.
* ``switchMap`` switches to the newest inner stream, which is useful for search
  requests where older results are no longer needed.
* ``concatMap`` queues work in order; ``mergeMap`` allows concurrent work.
* ``catchError`` maps or recovers from an error in a stream.
* ``AsyncPipe`` subscribes for a template and cleans up with that view;
  ``takeUntilDestroyed`` can help manage subscriptions in imperative code.

Use a ``Subject`` only when code needs an explicit event source. A
``BehaviorSubject`` stores a current value and sends it to new subscribers;
other subject types have different replay behavior. Prefer Signals for
synchronous view state and derived values; keep RxJS for async
streams, cancellation, time-based operations, and stream composition.


.. _why-angular-in-2026:

Framework Capabilities
----------------------

Angular provides components, templates, dependency injection, routing, forms,
HTTP, testing, server rendering, and internationalization through its framework
and maintained packages. The CLI scaffolds projects, runs development and test
commands, builds deployable output, and supports migrations with ``ng update``.
The exact APIs and compatibility requirements depend on the Angular major
version; check the installed version and official compatibility table before
copying version-specific examples.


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

Signals are reactive values built into Angular. A writable signal stores a
value, a computed signal derives a value from other signals, and an effect runs
work in response to signal changes. A signal read in a template establishes a
reactive dependency so Angular can keep the view current. Signals complement
RxJS; they do not replace streams used for asynchronous work or event sequences.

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

- **Fine-Grained Reactivity**: A signal read by a consumer establishes a dependency that Angular can use when updating that consumer.
- **Derived Values**: Computed signals cache a derivation until one of its tracked dependencies changes.
- **Local State**: Callable reads and explicit updates make signal state easy to use in component logic and templates.
- **Interop**: Angular provides interop utilities for applications that combine signals and RxJS.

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
.. _angular-performance:

Performance Optimization
------------------------

Optimize against a measured bottleneck. Establish a repeatable production-build
baseline, profile a representative user flow, and compare the same route,
device, network, and data after a change. Signals, standalone components,
hydration, or a state library do not guarantee a particular performance gain
on their own.

* **Loading:** Lazy-load routes that are not needed at startup and use
  ``@defer`` for suitable below-the-fold or optional content. Review the
  initial bundle and configure build budgets for the application.
* **Rendering:** Give repeated views stable tracking keys, avoid expensive
  template expressions and repeated work in lifecycle hooks, and review change
  detection strategy, including ``OnPush``, when profiling points to
  unnecessary checks.
* **Images and server rendering:** Prioritize the image that contributes to
  initial content, defer offscreen media, and evaluate SSR or prerendering when
  first-render speed or indexing is important.
* **Measurement:** Use browser performance tools and Angular DevTools to locate
  the expensive route, component, or operation before changing architecture.

Recheck bundle size, rendering behavior, accessibility, and Core Web Vitals
after the change. Keep optimizations that improve the measured user experience
without making the application harder to maintain.


.. _angular-testing:

Testing Angular Applications
----------------------------

Test behavior at the level where it matters. Unit tests cover pure functions
and service logic; component tests exercise rendered output and user actions;
integration tests cover boundaries such as HTTP and routing; end-to-end tests
verify important user journeys in a browser. Keep tests focused on observable
behavior rather than Angular implementation details.

New CLI projects include a test setup, and ``ng test`` runs the project's
configured unit test target. Angular CLI's current setup uses Vitest; existing
projects may use Jasmine and Karma. The runner depends on the Angular CLI
version and workspace configuration, so inspect the generated setup before
changing it. Test components, services, pipes, and routing behavior. Cover
loading, success, empty, validation, and failure states, and use HTTP testing
utilities such as ``HttpTestingController`` instead of calling a real backend
from unit tests. Use ``TestBed`` where Angular's testing environment is needed
to create a component or configure its providers.


.. _angular-deployment:

Production Build and Deployment
-------------------------------

Create and inspect a production build before publishing it:

.. code-block:: bash

   ng build

The CLI writes build artifacts under the configured output path, commonly
``dist/``. Deploy the browser output to static hosting or a CDN for a
client-rendered application. For server-side or hybrid rendering, deploy the
server artifact and runtime required by that build. Configure client-side route
fallbacks when using static hosting, HTTPS and cache headers for production,
and health checks or a rollback path for releases.

Keep API endpoints and public configuration specific to each environment. A
browser bundle is public: do not put private keys, database credentials, or
server-only secrets in Angular environment files. Automate repeatable builds,
tests, and deployment through the repository's CI/CD system, with credentials
stored in the hosting platform's secret manager. Firebase Hosting, Netlify, and
Vercel are examples of managed hosting options; compare their routing, server
rendering, caching, and deployment requirements with the application's build.


Project-Based Practice
----------------------

Build a small application in stages so each project exercises the concepts
above:

* **Task tracker:** Components, bindings, forms, validation, and browser state.
* **Admin dashboard:** Routing, lazy loading, services, HTTP, and table or chart
  components.
* **Commerce catalog:** Search and detail routes, server-backed filters, cart
  state, form submission, and request failure handling.
* **Live support view:** Observable event streams, reconnect and loading states,
  component tests, and a production deployment.

For each project, include keyboard-accessible controls, useful empty and error
states, tests for important behavior, a production build, and a short README
that explains setup and deployment.

Development tools can include Angular CLI, TypeScript, RxJS, Git and GitHub,
and an editor such as VS Code. Add a state library, CSS framework such as
Tailwind CSS or Bootstrap, or a UI component library when the application needs
its capabilities; keep the initial toolchain small enough to understand.


Practical Working Habits
------------------------

* Build features in small increments and run the application after each change.
* Prefer reusable components and services with clear boundaries over one large
  component that owns an entire feature.
* Read the official guide for the installed Angular version when an API changes.
* Keep dependencies current through reviewed, incremental updates.
* Measure performance and add state-management or UI libraries in response to
  a concrete need.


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

- `Angular Essentials <https://angular.dev/essentials>`__
- `Angular Components <https://angular.dev/guide/components>`__
- `Angular Lifecycle <https://angular.dev/guide/components/lifecycle>`__
- `Angular Directives <https://angular.dev/guide/directives>`__
- `Angular Pipes <https://angular.dev/guide/templates/pipes>`__
- `Angular Routing <https://angular.dev/guide/routing>`__
- `Dependency Injection <https://angular.dev/guide/di>`__
- `HTTP Client <https://angular.dev/guide/http>`__
- `Angular Forms <https://angular.dev/guide/forms>`__
- `Angular Testing <https://angular.dev/guide/testing>`__
- `Angular Performance <https://angular.dev/best-practices/runtime-performance>`__
- `Angular Deployment <https://angular.dev/tools/cli/deployment>`__
- `TypeScript Handbook <https://www.typescriptlang.org/docs/handbook/intro.html>`__
- `Angular signals <https://angular.dev/guide/signals>`__
- `RxJS interop <https://angular.dev/ecosystem/rxjs-interop>`__
- `Zoneless change detection <https://angular.dev/guide/zoneless>`__
- `Hydration <https://angular.dev/guide/hydration>`__
- `Version compatibility <https://angular.dev/reference/versions>`__
- `Official roadmap <https://angular.dev/roadmap>`__
