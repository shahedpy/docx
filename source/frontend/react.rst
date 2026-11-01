React
======

For the complete 6-month learning sequence, see the
:doc:`Frontend Development Roadmap <roadmap>`.

Project Setup
-------------

Create React App is deprecated for new projects. For a small client-side
practice app, use Vite with its React template. For routing, server rendering,
and integrated data loading, compare the frameworks in React's official
setup guide. Use a Node.js version supported by the selected tool.

.. code-block:: bash

   npm create vite@latest my-app -- --template react
   cd my-app
   npm install
   npm run dev

Verify a production build with ``npm run build`` and preview it locally with
``npm run preview``. The preview server is for checking the build, not production
hosting.


Rendering and State
-------------------

.. figure:: assets/react-topic-map.svg
   :alt: A browser interaction queues a state update. React renders components using props and state
         to calculate the next UI tree, then commits necessary DOM changes. The browser displays the
         result. The loop is driven by specific state updates, not an undifferentiated feedback
         orbit.
   :align: center
   :width: 100%
   :class: topic-infographic

   An interaction updates state, which describes the next UI.

- React.createElement: A method to create a React element.
- JSX: A syntax extension for JavaScript that allows you to write HTML-like code in your React components.
- Advanced JSX: A more complex version of JSX that allows you to use JavaScript expressions and functions within your JSX code.
- React DOM: A package that provides DOM-specific methods for rendering React components in the browser.
- Components: The building blocks of a React application. Components can be functional or class-based and can manage their own state and lifecycle methods.
- Props: Short for "properties," props are a way to pass data from a parent component to a child component in React. They are read-only and cannot be modified by the child component.
- State: A way to manage data that can change over time in a React component.
- Hooks: Functions that allow you to "hook into" React state and lifecycle features from function components.
- Rules of React: Guidelines for writing effective React code.
- Closures: Functions that have access to variables from their outer scope.
- Events: Actions that occur in the browser, such as clicks or key presses.
- Immutability: The principle that data should not be modified after it is created.
- Array immutability: The practice of not modifying arrays directly, but instead creating new arrays with the desired changes.
- State with Arrays: Managing array data within React component state.
- Object immutability: The practice of not modifying objects directly, but instead creating new objects with the desired changes.
- State with Objects: Managing object data within React component state.
- Accessibility: Ensuring that React applications are usable by people with disabilities.
- Lazy loading: A technique for loading resources only when they are needed.
- Forms: Handling user input and form submission in React applications.
- Functional state updates: Pass an updater such as ``setCount(count => count + 1)`` when the next state depends on the previous state.
- Effect hook: A hook for handling side effects in functional components.
- Component lifecycle: The series of stages that a React component goes through from creation to destruction.
- Advanced State: More complex patterns for managing and manipulating state in React applications.
- Effect performance: Optimizing the performance of effect hooks in React applications.
- Advanced Hooks: More advanced hook implementations and use cases.
- Tanstack query: A data fetching library for React applications.
- Context: A way to pass data through the component tree without having to pass props down manually at every level.
- React Router: A library for handling routing in React applications.
- Lifting state up: A technique for sharing state between components by moving it up to a common parent.
- Virtual DOM: A programming concept for efficiently updating the actual DOM by maintaining a lightweight representation in memory.
- Suspense: A feature for handling asynchronous operations in React applications.
- Document metadata: Information about the document that is not part of the document's content.
- React Server Components: Components that can run on the server and be rendered on the client.
- Client-Server Boundary: The line between client-side and server-side code in a React application.
- "use client" directive: A directive for specifying that a component should run on the client.
- "use server" directive: Marks Server Functions callable from a client in a compatible framework; it does not mark a Server Component.
- ``use`` API: Reads a resource such as a Promise or context during rendering; it does not call other hooks.
- Async components: Server Components can use ``async``/``await`` in a compatible framework; client components use supported data-loading and Suspense patterns.
- React DevTools: A browser extension for debugging React applications.
- React Profiler: A tool for measuring the performance of React components.
- React Testing Library: A library for testing React components.
- Jest: A JavaScript testing framework commonly used with React applications.
- React Native: A framework for building native mobile applications using React.
- React Native CLI: A command-line interface for creating and managing React Native projects.
- Expo: A set of tools and services for building React Native applications.
- React Native components: The building blocks of a React Native application, such as View, Text, and Image.
- React Native APIs: A set of APIs for accessing native device features in React Native applications, such as the Camera API and the Geolocation API.
- React Native navigation: Libraries and techniques for handling navigation in React Native applications, such as React Navigation and React Native Navigation.
- React Native performance optimization: Techniques for improving the performance of React Native applications, such as using FlatList for rendering large lists and optimizing image loading.
- React Native testing: Tools and techniques for testing React Native applications, such as Jest and React Native Testing Library.

References
----------

- `React project setup <https://react.dev/learn/creating-a-react-app>`__
- `Create React App deprecation <https://react.dev/blog/2025/02/14/sunsetting-create-react-app>`__
- `React use API <https://react.dev/reference/react/use>`__
- `Server Functions directive <https://react.dev/reference/rsc/use-server>`__
