.. _structured-programming-language:

Structured Programming Language
================================

Overview
--------

Structured programming is a programming approach that organizes control flow
into clear, nested blocks. It relies on sequence, selection, and iteration
instead of unrestricted jumps, making the path through a program easier to
read, test, and reason about.

Strictly speaking, structured programming is not one programming language. A
structured programming language is a language that provides constructs such as
conditions, loops, functions, and modules that support this approach. Most
modern languages are multi-paradigm, so they can be used in structured code
alongside procedural, object-oriented, or functional techniques.

Core Control Structures
-----------------------

Structured programs are built from a small set of predictable control-flow
forms:

Sequence
    Statements run in order, from the first operation to the last.

Selection
    A condition chooses between alternative paths, usually with ``if``/``else``
    or ``switch``/``match``.

Iteration
    A loop repeats a block while a condition holds or for each item in a
    collection.

Subroutines and modules
    Functions, procedures, and modules divide a large task into named units
    with focused responsibilities.

These structures can be nested. For example, a loop can contain a condition,
and a function can call another function, while each block still has a clear
purpose and boundary.

Example
-------

The following function uses sequence, iteration, and selection to summarize a
list of scores:

.. code-block:: python

   def summarize_scores(scores):
       passed = 0
       total = 0

       for score in scores:
           total += score
           if score >= 40:
               passed += 1

       average = total / len(scores) if scores else 0
       return passed, average

The function has a clear entry point, processes each value in a loop, chooses
whether each score passes, and returns one result. The control flow can be
followed without jumping to unrelated statements elsewhere in the program.

Design Principles
-----------------

Use these principles when writing structured code:

- Give each function one understandable responsibility.
- Keep conditions and loops small enough to follow locally.
- Prefer early validation and clear error paths over deeply nested branches.
- Give variables and functions names that describe their purpose.
- Keep side effects at visible boundaries such as functions that save, send,
  or update data.
- Replace repeated control-flow fragments with a focused function when that
  improves readability.

Classical structured programming often describes blocks as having one entry
and one exit. This is a useful discipline for keeping control flow explicit,
but it should not be applied mechanically. An early return or an exception can
make modern code clearer when it prevents unnecessary nesting and is used
consistently.

Languages Commonly Used for Structured Code
-------------------------------------------

The following languages provide structured control-flow constructs:

- **Pascal** — designed with structured programming and teaching in mind.
- **C** — provides blocks, conditions, loops, and functions, although it also
  exposes lower-level features such as ``goto``.
- **Ada** — emphasizes explicit structure, strong typing, and readable control
  flow.
- **Python** — uses indentation to make nested blocks visible.
- **Go** — provides straightforward blocks, loops, functions, and packages.
- **Java, C#, and Kotlin** — combine structured control flow with
  object-oriented features.

These are examples rather than an exclusive classification. A language may
support structured programming even when it is primarily known for another
paradigm.

Benefits and Limitations
------------------------

Structured programming is especially useful when the main challenge is
understanding the order and conditions of operations.

Benefits include:

- predictable control flow;
- easier code review and debugging;
- smaller units that can be tested independently; and
- fewer accidental paths caused by arbitrary jumps.

Structured control flow alone does not solve every design problem. A large
program can still become difficult to maintain if its data boundaries,
dependencies, and responsibilities are unclear. Use modules, data structures,
interfaces, tests, and suitable architectural boundaries as the system grows.

Structured, Procedural, and Object-Oriented Programming
-------------------------------------------------------

The terms describe related but different concerns:

- **Structured programming** focuses on how control flow is expressed.
- **Procedural programming** organizes behavior around procedures or
  functions.
- **Object-oriented programming** organizes state and behavior around objects.

An object-oriented program can use structured control flow inside each method.
Likewise, a procedural program can use structured functions and modules. These
approaches are complementary rather than mutually exclusive.

.. legacy-anchor:: when-to-use-it

Use Cases
---------

Prefer structured techniques when:

- implementing an algorithm with clear steps and branches;
- writing scripts, command-line tools, or data-processing jobs;
- building small utilities where explicit control flow is more useful than a
  large abstraction layer; or
- teaching and reviewing the fundamentals of program execution.

Related Topics
--------------

- :doc:`Fundamentals of Programming <fundamentals>`
- :doc:`Object-Oriented Programming Language <object_oriented_programming>`
- :doc:`Python <python>`
- :doc:`Code Quality Warning Signs <code_quality_warning_signs>`
