Fundamentals of Programming
===========================

.. figure:: assets/fundamentals-of-programming-topic-map.svg
   :alt: A problem specification asks for the sum of two values. Named numeric variables feed an
         addition algorithm expressed in Python. Execution produces a numeric result. The example
         links problem, representation, algorithm, language, and runtime without an arbitrary wavy
         path.
   :align: center
   :width: 100%
   :class: topic-infographic

   Programming expresses an algorithm for a concrete input and result.

.. _what-is-programming:

Programming
-----------

Programming is writing computer code to create a program that solves a problem. A program implements an **algorithm**: a finite, well-defined sequence of steps that computes a result or solves a problem. Algorithms can be represented as pseudocode or a flow chart and then translated into a programming language.

To tell a computer to do something, a program must be written to tell it exactly what to do and how to do it. If an algorithm has been designed, the computer program will follow this algorithm, step-by-step, which will tell the computer exactly what it should do. For an applied interactive example tracing input capture, type casting, and arithmetic evaluation, see :ref:`python-triangle-area-calculation`. For multiway conditional branching and score evaluation logic, see :ref:`python-grade-calculation-multiway-branching`. For the foundational hardware organization that fetches, decodes, and executes these instructions, see :doc:`Computer System Architecture and Organization <computer_architecture>`.

.. _programming-variables:

Variables and Data Types
------------------------

A **variable** is a name associated with a value that a program can read or assign. Exact type and storage rules depend on the language: in Python, a name refers to an object and can later be bound to an object of another type. Values have types. Statically typed languages constrain variable types; dynamically typed languages such as Python allow a name to refer to values of different types. Common data types include:

- **Integer**: Whole numbers (e.g., -1, 0, 1, 2).
- **Float**: Approximate floating-point numbers (e.g., 3.14, -0.001).
- **String**: A sequence of characters (e.g., "Hello, World!").
- **Boolean**: Represents true or false values.

.. _compiler-and-interpreter:

Compiler and Interpreter
------------------------

A **compiler** translates source code, or an intermediate representation of
it, into another form before that code runs. An **interpreter** executes
program instructions through a runtime. Many language implementations combine
these approaches: CPython compiles Python source into bytecode, then its
interpreter executes that bytecode; some runtimes also compile frequently used
code while the program is running. The distinction is about the implementation
steps, not simply “whole program” versus “one line at a time.”

.. _computer-science-quick-review:

Computer Science Quick Review
-----------------------------

Use this topic summary to connect programming concepts with related guides.
Follow the links for complete explanations and examples.

.. list-table:: Foundational computer science concepts
   :header-rows: 1
   :widths: 26 50 24

   * - Topic
     - Summary
     - Learn more
   * - HTML
     - HyperText Markup Language; it describes the structure and meaning of web content.
     - :doc:`HTML <../frontend/html>`
   * - Compilers and Interpreters
     - A compiler translates code before execution; an interpreter executes instructions through a runtime. Real language toolchains can use both.
     - :ref:`Compiler and Interpreter <compiler-and-interpreter>`
   * - CPU
     - Central Processing Unit, the processor that executes machine instructions.
     - :doc:`Computer Architecture <computer_architecture>`
   * - Operating Systems
     - System software that manages computer resources and provides common services to applications.
     - :doc:`Operating System <../operating_system/index>`
   * - URLs
     - Uniform Resource Locator, an address that identifies a resource and how to access it.
     - :doc:`URLs <../networking/url>`
   * - Stacks and LIFO
     - A stack: the most recently added item is removed first.
     - :doc:`Data Structures <../dsa/data_structures>`
   * - Variables
     - A name associated with a value that a program can read or assign.
     - :ref:`Variables and Data Types <programming-variables>`
   * - RAM
     - Random Access Memory, volatile working memory used by running programs and data.
     - :doc:`Computer Architecture <computer_architecture>`
   * - HTTP and HTTPS
     - HTTPS is HTTP protected by TLS, which encrypts and integrity-protects traffic and supports server authentication.
     - :doc:`HTTP and HTTPS <../networking/http>`
   * - Algorithms
     - A finite, well-defined sequence of steps for solving a problem or computing a result.
     - :doc:`Data Structures and Algorithms <../dsa/index>`
   * - Object-Oriented Programming
     - Object-Oriented Programming, which organizes software around objects with state and behavior.
     - :doc:`Object-Oriented Programming <object_oriented_programming>`
   * - Android Development Languages
     - Kotlin is Android’s Kotlin-first direction; Java is also supported and interoperates with Kotlin.
     - `Android Kotlin-first approach <https://developer.android.com/kotlin/first>`__

Naming Conventions
------------------

Consistent naming conventions improve code readability and maintainability. Here are some common practices:

- **Variables**: Use meaningful names (e.g., `totalCount` instead of `x`).
- **Constants**: Use uppercase letters with underscores (e.g., `MAX_SIZE`).
- **Functions**: Use verbs and follow the language convention: ``calculate_total()`` in Python or ``calculateTotal()`` in JavaScript.
- **Classes**: Use nouns and PascalCase (e.g., `ShoppingCart`).

Types of Programming Languages
------------------------------

Programming languages can be grouped into several paradigms, each emphasizing
different ways of structuring logic and solving problems. These categories can
overlap: a language can support structured, procedural, object-oriented, and
functional techniques at the same time.

1. Imperative Programming
    - Focuses on describing how a program operates.
    - Uses statements to change a program's state.
    - Examples: C, C++, Java , Python, Ruby, etc.

2. Declarative Programming
    - Focuses on what the program should accomplish without specifying how.
    - Examples: SQL, HTML, CSS, etc.

3. Functional Programming
    - Treats computation as the evaluation of mathematical functions.
    - Avoids changing-state and mutable data.
    - Examples: Haskell, Lisp, Scala, SML, F#, etc.

4. Object-Oriented Programming (OOP)
    - Organizes code into "objects" that contain data and methods.
    - Promotes code reusability and modularity.
    - Examples: Python, Ruby, Java, C++, C#, Visual Basic .NET, etc.
    - See :doc:`Object-Oriented Programming Language <object_oriented_programming>`
      for the core concepts and trade-offs.

5. Procedural Programming
    - Based on the concept of procedure calls.
    - Structures the program as a sequence of procedures or routines.
    - Examples: Pascal, C, Fortran, C#, etc.

6. Structured Programming
    - Organizes control flow around sequence, selection, and iteration.
    - Favors clear blocks and predictable control flow over unrestricted jumps.
    - See :doc:`Structured Programming Language <structured_programming>` for
      details and examples.

7. Scripting Programming Languages
    - Designed for automating tasks and manipulating data.
    - Often interpreted rather than compiled.
    - Examples: JavaScript, PHP, Perl, Ruby, etc.

8. Logic Programming Languages
    - Based on formal logic.
    - Programs consist of a set of sentences in logical form, expressing facts and rules about some problem domain.
    - Examples: PROLOG, Datalog, Absys, ALF, etc.
