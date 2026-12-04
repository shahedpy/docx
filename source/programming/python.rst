.. _python:

Python
======

.. figure:: assets/python-learning-roadmap.svg
   :alt: A structured five-stage learning progression for Python: Stage 1 covers basics, variables, operators, I/O, strings, lists, tuples, and sets; Stage 2 covers conditionals, loops, loop control, functions, arguments, scope, and lambdas; Stage 3 covers dictionaries, comprehensions, modules, file I/O, exception handling, and OOP; Stage 4 covers iterators, generators, decorators, context managers, virtual environments, ecosystem libraries, APIs, and databases; Stage 5 builds real-world CLI and data projects.
   :align: center
   :width: 100%
   :class: topic-infographic

   Master Python through a five-stage progression from language syntax and data models to production applications.

Overview
--------

Python is an interpreted, high-level, dynamically typed programming language
designed for code clarity and developer productivity. It supports procedural,
object-oriented, and functional programming paradigms, powered by an extensive
standard library ("batteries included") and a vast ecosystem of third-party
packages.

This guide provides a comprehensive step-by-step curriculum organized across
five developmental stages, followed by deep language references, a fast-lookup
syntax cheat sheet and quick reference, modular package architecture, and
production design patterns.

.. _python-learning-roadmap:

Step-by-Step Learning Roadmap
-----------------------------

Progress sequentially through these five developmental stages:

1. :ref:`Stage 1: Python Basics <python-stage-1-basics>`: Environment setup,
   scalar data types, operators, formatted input/output, strings, lists, tuples,
   and sets.
2. :ref:`Stage 2: Control Flow & Functions <python-stage-2-control-flow-functions>`:
   Conditional branching, loop constructs (``for``, ``while``, ``else``), loop
   controls (``break``, ``continue``, ``pass``), function definitions,
   argument unpacking (``*args``, ``**kwargs``), variable scope (LEGB), and
   functional tools (``lambda``, ``map``, ``filter``).
3. :ref:`Stage 3: Intermediate Python <python-stage-3-intermediate>`: Hash
   tables and dictionaries, list and dictionary comprehensions, modular package
   architecture, file I/O (text, CSV, JSON), exception handling architectures,
   and object-oriented programming (OOP).
4. :ref:`Stage 4: Advanced Concepts <python-stage-4-advanced>`: Iterator
   protocols, custom generator pipelines, closures, decorators, context
   managers (``with`` statement), virtual environment management, ecosystem
   libraries (NumPy and Pandas), HTTP REST APIs, and relational database
   persistence with SQLite. Apply these concepts through
   :ref:`production Python practices <production-python>`.
5. :ref:`Stage 5: Python for Practical Projects <python-stage-5-projects>`:
   Production project blueprints, including an interactive Command-Line Interface
   (CLI) Task Manager and an automated Web Scraping & Data Analysis ETL
   Pipeline.

---

.. _python-stage-1-basics:

Stage 1: Python Basics
----------------------

Stage 1 establishes working familiarity with the Python runtime, scalar data
types, expressions, formatted input/output, and fundamental collection types.

Introduction to Python & Setup
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Python code is compiled into bytecode and executed by the CPython virtual
machine (or alternative runtimes such as PyPy). Verify the active interpreter
version and start the interactive Read-Eval-Print Loop (REPL):

.. code-block:: bash

   # Verify interpreter version
   python3 --version

   # Launch interactive REPL
   python3

Execute standalone scripts from the command line:

.. code-block:: bash

   python3 script.py

Use the standard script entrypoint idiom to allow a file to run as an executable
script while remaining safely importable by other modules without unintended side
effects:

.. code-block:: python

   def main() -> None:
       print("Python environment initialized successfully.")

   if __name__ == "__main__":
       main()

Variables & Data Types
~~~~~~~~~~~~~~~~~~~~~~

In Python, variables are named references bound to objects in memory; they are
not typed memory containers. Multiple names can reference the same object.

Core scalar data types include:

* ``int``: Arbitrary-precision integers (e.g., ``42``, ``-1000``).
* ``float``: IEEE 754 double-precision floating-point numbers (e.g., ``3.14159``).
* ``str``: Immutable sequences of Unicode codepoints surrounded by either single
  quotes (``'hello'``) or double quotes (``"hello"``).
* ``bool``: Truth values (``True`` or ``False``).
* ``NoneType``: The singleton ``None``, representing the absence of a value.

Beyond scalar primitives, Python provides built-in collection types to organize
multiple values: lists (``[1, 2, 3]``), tuples (``(1, 2, 3)``), sets
(``{1, 2, 3}``), and dictionaries (``{"key": "value"}``).

Inspect runtime identity with ``id()`` and data types with ``type()``:

.. code-block:: python

   count: int = 10
   rate: float = 0.05
   label: str = "Active"
   is_ready: bool = True
   payload: None = None

   print(type(count))  # <class 'int'>
   print(id(count))    # Memory address integer

Operators & Expressions
~~~~~~~~~~~~~~~~~~~~~~~

Python provides a complete set of operators for arithmetic, comparison, logical,
bitwise, and identity operations:

.. code-block:: python

   # Arithmetic
   total = 10 + 5    # Addition (15)
   diff = 10 - 5     # Subtraction (5)
   prod = 10 * 5     # Multiplication (50)
   quot = 10 / 4     # True float division (2.5)
   floor = 10 // 4   # Floor integer division (2)
   rem = 10 % 3      # Modulo remainder (1)
   power = 2 ** 8    # Exponentiation (256)

   # Comparison
   is_equal = (total == 15)      # True
   is_greater = (diff > 10)      # False

   # Logical (with short-circuit evaluation)
   is_valid = is_equal and not is_greater  # True
   has_option = is_greater or True         # True

   # Augmented assignment
   total += 10       # total is now 25

   # Identity vs Equality
   a = [1, 2, 3]
   b = [1, 2, 3]
   print(a == b)     # True (values are equivalent)
   print(a is b)     # False (distinct objects in memory)

Input & Output Functions
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``print()`` for console output and ``input()`` for user input. Because
``input()`` always returns a string, cast numeric inputs explicitly:

.. code-block:: python

   # Formatted output with print parameters
   print("Processing", "batch", sep=" - ", end="...\n")

   # Formatted string literals (f-strings)
   user = "Asha"
   score = 94.652
   print(f"Student: {user} | Score: {score:.2f} | Passing: {score >= 70}")

   # f-string debugging syntax (Python 3.8+)
   threshold = 80
   print(f"{threshold=}")  # Output: threshold=80

.. _python-triangle-area-calculation:

Interactive Input and Type Conversion: Triangle Area Calculation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A fundamental programming pattern is the **Input-Process-Output (IPO)** model:
capturing user input from the console, parsing and validating that data into
typed representations, executing algorithmic or mathematical operations, and
emitting the computed result to standard output.

A classic implementation calculates the area of a triangle from user-provided
base and height dimensions:

.. figure:: assets/python-triangle-area-ipo-flow.svg
   :alt: Architectural data flow of the Python triangle area calculation: standard input captures string tokens for base and height, explicit float casting converts strings to IEEE 754 floating-point numbers, the arithmetic expression 0.5 * base * height computes half the bounding rectangle, and print transmits the result to stdout.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Input-Process-Output (IPO) architecture: interactive user input is captured as text, cast to numeric floats, evaluated geometrically, and emitted to standard output.

.. code-block:: python

   base = float(input("Enter value for base: "))
   height = float(input("Enter value for height: "))
   result = 0.5 * base * height
   print(result)

Execution Mechanics
"""""""""""""""""""

When this script executes, the CPython runtime performs four sequential phases:

1. **Console Input Capture (``input()``)**:
   The built-in ``input()`` function outputs the prompt string to standard output
   (``sys.stdout``) and suspends execution until the user enters characters into
   standard input (``sys.stdin``) terminated by a newline (``\n``). It **always**
   returns the captured characters as a string (``str``), such as ``"10"`` or ``"6.5"``,
   even if the input consists exclusively of numeric digits.

2. **Explicit Type Casting (``float()``)**:
   Python is strongly typed and does not implicitly coerce strings to numbers in
   arithmetic expressions. Attempting ``"10" * 0.5`` raises a runtime ``TypeError``.
   Passing the input string to ``float()`` invokes CPython's string-to-float
   parser, which parses the ASCII string and allocates an IEEE 754 double-precision
   (64-bit) floating-point number in memory. The variable names ``base`` and
   ``height`` are then bound to these respective float objects.

3. **Geometric Arithmetic Evaluation (``0.5 * base * height``)**:
   The mathematical formula for the area of a triangle with base :math:`b` and
   perpendicular height :math:`h` is:

   .. math::

      \text{Area} = \frac{1}{2} \times b \times h = 0.5 \times b \times h

   The arithmetic operator ``*`` performs floating-point multiplication from left
   to right (``(0.5 * base) * height``). Geometrically, a triangle occupies exactly
   half the area of a bounding rectangle of dimensions :math:`b \times h`. The
   computed floating-point result is bound to the identifier ``result``.

4. **Standard Output Emission (``print()``)**:
   The ``print()`` function converts the float object bound to ``result`` into a
   human-readable string representation via ``str()`` and flushes it to
   ``sys.stdout``, terminated by a default newline (``\n``).

Production Patterns: Robust Validation and Formatting
"""""""""""""""""""""""""""""""""""""""""""""""""""""

In production CLI scripts and reusable modules, interactive inputs must account
for invalid inputs (such as non-numeric strings) and domain constraints (such as
non-positive geometric lengths):

.. code-block:: python

   def calculate_triangle_area(base: float, height: float) -> float:
       """Calculate the area of a triangle given its base and perpendicular height.

       :param base: Length of the triangle base (must be strictly positive).
       :param height: Perpendicular altitude of the triangle (must be strictly positive).
       :return: Calculated geometric area.
       :raises ValueError: If base or height are non-positive.
       """
       if base <= 0 or height <= 0:
           raise ValueError(
               f"Triangle dimensions must be strictly positive: base={base}, height={height}"
           )
       return 0.5 * base * height


   def run_interactive_triangle_calculator() -> None:
       """Run an interactive console session with defensive error handling."""
       try:
           raw_base = input("Enter value for base: ")
           base = float(raw_base)

           raw_height = input("Enter value for height: ")
           height = float(raw_height)

           result = calculate_triangle_area(base, height)
           print(f"Triangle Area: {result:.2f} sq units")
       except ValueError as err:
           print(f"Input Error: Invalid numeric dimension ({err})")


   if __name__ == "__main__":
       # Verification assertions
       assert calculate_triangle_area(10.0, 6.0) == 30.0
       assert calculate_triangle_area(5.5, 4.0) == 11.0
       print("All unit assertions passed.")

Strings & String Operations
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Strings are immutable sequences. Modifying a string creates a new string object:

.. code-block:: python

   text = "  python architecture and design  "

   cleaned = text.strip()               # Remove surrounding whitespace
   upper_case = cleaned.upper()         # "PYTHON ARCHITECTURE AND DESIGN"
   words = cleaned.split(" ")           # ['python', 'architecture', 'and', 'design']
   kebab = "-".join(words)              # "python-architecture-and-design"
   replaced = kebab.replace("design", "patterns")

   print(cleaned.startswith("python"))  # True
   print("arch" in cleaned)             # True (substring check)
   print(cleaned[:6])                   # "python" (slicing)
   print(cleaned[::-1])                 # Reversed string: "ngised dna erutcetihcra nohtyp"
   print(cleaned == cleaned[::-1])      # False (palindrome check)

A negative slice step ``[::-1]`` reverses a sequence. For full palindrome
verification patterns, phrase normalization, and performance trade-offs, see
:ref:`python-palindrome-check`.

Lists & List Methods
~~~~~~~~~~~~~~~~~~~~

Lists are ordered, mutable sequences that support dynamic resizing:

.. code-block:: python

   items = ["app", "db"]
   items.append("cache")            # Append to end: ['app', 'db', 'cache']
   items.insert(1, "queue")         # Insert at index: ['app', 'queue', 'db', 'cache']
   items.extend(["worker", "log"])  # Extend with iterable

   last = items.pop()               # Removes and returns 'log'
   items.remove("db")               # Removes first occurrence of 'db'

   items.sort()                     # In-place sort
   sorted_copy = sorted(items)      # Returns a new sorted list

   # Shallow copy vs aliasing
   alias = items                    # Binds same object
   copy_items = items.copy()        # Shallow copy

Tuples & Sets
~~~~~~~~~~~~~

Tuples are immutable sequences, ideal for fixed records and dictionary keys. Sets
are unordered collections of unique, hashable objects:

.. code-block:: python

   # Tuples (immutable sequence)
   point = (10, 20)
   single = (42,)                   # Trailing comma required for single-element tuple
   x, y = point                     # Unpacking

   # Sets (unique, hashable elements)
   frontend = {"html", "css", "js", "react"}
   backend = {"python", "sql", "js", "docker"}

   # Mathematical set operations
   shared = frontend & backend          # Intersection: {'js'}
   all_skills = frontend | backend      # Union
   frontend_only = frontend - backend   # Difference
   symmetric = frontend ^ backend       # Symmetric difference (in either, not both)

For comprehensive tuple declaration patterns (empty, mixed-type, nested, and
singleton tuples) and immutability behavior, see :ref:`Tuples <python-tuples>`.

---

.. _python-stage-2-control-flow-functions:

Stage 2: Control Flow & Functions
---------------------------------

Stage 2 develops structured execution flow, branching logic, loop controls,
reusable functions, scope management, and functional primitives.

Conditional Statements (if/elif/else)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Branch execution based on boolean conditions. Use conditional expressions
(ternary operator) for concise value assignments:

.. code-block:: python

   status_code = 404

   if status_code == 200:
       message = "OK"
   elif status_code == 404:
       message = "Resource Not Found"
   elif status_code >= 500:
       message = "Server Error"
   else:
       message = "Unhandled Status"

   # Conditional expression (ternary)
   access_level = "Admin" if status_code == 200 else "Guest"

.. _python-grade-calculation-multiway-branching:

Multiway Conditional Branching: Academic Grade Evaluation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A fundamental application of multiway conditional branching (``if``, ``elif``,
``else``) is partitioning continuous or discrete numerical inputs into discrete
categories or rating tiers. In an academic grading system, student marks captured
from standard input are evaluated against threshold boundaries to assign standard
letter marks.

.. figure:: assets/python-conditional-grade-evaluation.svg
   :alt: Architectural data flow of multiway conditional branching in Python: standard input captures numeric marks as text, int() casts the token to a signed integer, a sequential if-elif-else cascade checks thresholds in descending order from 80 down to 32 with short-circuit bypassing, and print transmits the resulting letter mark to stdout.
   :align: center
   :width: 100%
   :class: topic-infographic

   Multiway conditional branching architecture: sequential threshold testing, short-circuit bypass mechanics, and discrete score interval mapping.

.. code-block:: python

   marks = int(input("Input Marks: "))

   if marks >= 80:
       print("A+")
   elif marks >= 70:
       print("A")
   elif marks >= 60:
       print("A-")
   elif marks >= 50:
       print("B")
   elif marks >= 40:
       print("C")
   elif marks > 32:
       print("D")
   else:
       print("F")

Execution Mechanics and Short-Circuit Flow
""""""""""""""""""""""""""""""""""""""""""

When this script executes, CPython evaluates expressions sequentially in top-to-bottom order:

1. **Input Parsing (``int(input())``)**:
   The built-in ``input("Input Marks: ")`` prompts the user on ``sys.stdout``,
   suspends execution until characters are entered on ``sys.stdin`` terminated by
   a newline (``\n``), and returns a string (``str``). The ``int()`` constructor
   parses this ASCII string into a CPython integer object, bound to the identifier
   ``marks``. Entering non-numeric text raises a runtime ``ValueError``.

2. **Sequential Threshold Evaluation**:
   Python evaluates each conditional expression sequentially:

   - ``marks >= 80``: Matches any score in :math:`[80, \infty)`. If true, emits ``"A+"``.
   - ``elif marks >= 70``: Evaluated **only** if ``marks >= 80`` was ``False``. Because the prior check failed, ``marks`` is already known to be :math:`< 80`. Thus, this branch effectively checks :math:`[70, 79]`. If true, emits ``"A"``.
   - ``elif marks >= 60``: Evaluated only if both earlier checks failed. Effectively checks :math:`[60, 69]`. If true, emits ``"A-"``.
   - ``elif marks >= 50``: Evaluated only if prior checks failed. Effectively checks :math:`[50, 59]`. If true, emits ``"B"``.
   - ``elif marks >= 40``: Evaluated only if prior checks failed. Effectively checks :math:`[40, 49]`. If true, emits ``"C"``.
   - ``elif marks > 32``: Evaluated only if prior checks failed. For integer values, ``marks > 32`` is equivalent to ``marks >= 33``, capturing :math:`[33, 39]`. If true, emits ``"D"`` (the minimum passing tier).
   - ``else``: Fallback branch entered unconditionally when all preceding boolean conditions evaluate to ``False`` (i.e., :math:`(-\infty, 32]`). Emits ``"F"``.

3. **Short-Circuit Bypass (Mutual Exclusion)**:
   In Python bytecode, each conditional branch terminates with a jump instruction
   (such as ``JUMP_FORWARD``). Once any ``if`` or ``elif`` condition evaluates to
   ``True``, CPython executes that branch's suite and immediately jumps to the end of
   the entire ``if-elif-else`` construct, bypassing all subsequent condition tests.

Threshold Ordering and Comparison Mechanics
"""""""""""""""""""""""""""""""""""""""""""

When mapping numerical ranges with multiway conditionals, **the ordering of checks is critical**:

- **Descending Ordering for Greater-Than-or-Equal (``>=``)**:
  Because each branch relies on the failure of preceding guards, checking thresholds
  from highest to lowest ensures mutually exclusive interval evaluation. If inverted
  to ascending order (e.g., checking ``marks > 32`` first), an input of ``95`` would
  satisfy ``95 > 32`` and immediately output ``"D"``, erroneously bypassing all higher
  distinctions.

- **Boundary Condition Semantics (``> 32`` vs ``>= 33``)**:
  For discrete integer data types, ``marks > 32`` includes all values :math:`\ge 33`.
  A score of exactly ``32`` evaluates to ``False`` and transitions to the ``else``
  fallback (``"F"``), cleanly demarcating the passing versus failing threshold.

Production Patterns: Domain Validation and Modular Design
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""

In production services (such as school management ERPs, grading pipelines, and API
backends), scripts must defend against invalid input formats and out-of-bounds
scores, while isolating grading rules into pure, testable functions:

.. code-block:: python

   def calculate_letter_grade(marks: int) -> str:
       """Calculate the academic letter grade for an integer score.

       :param marks: Obtained score (must fall within the closed interval [0, 100]).
       :return: Corresponding academic letter grade.
       :raises ValueError: If marks fall outside [0, 100].
       """
       if not (0 <= marks <= 100):
           raise ValueError(f"Marks must be between 0 and 100, received: {marks}")

       if marks >= 80:
           return "A+"
       if marks >= 70:
           return "A"
       if marks >= 60:
           return "A-"
       if marks >= 50:
           return "B"
       if marks >= 40:
           return "C"
       if marks > 32:
           return "D"
       return "F"


   def run_interactive_grading_session() -> None:
       """Prompt the user for marks and display the calculated grade with defensive handling."""
       try:
           raw_input = input("Input Marks: ")
           marks = int(raw_input)
           grade = calculate_letter_grade(marks)
           print(f"Assigned Grade: {grade}")
       except ValueError as err:
           print(f"Grading Error: Invalid input ({err})")


   if __name__ == "__main__":
       # Verification assertions across all threshold boundaries
       assert calculate_letter_grade(100) == "A+"
       assert calculate_letter_grade(80) == "A+"
       assert calculate_letter_grade(79) == "A"
       assert calculate_letter_grade(70) == "A"
       assert calculate_letter_grade(69) == "A-"
       assert calculate_letter_grade(60) == "A-"
       assert calculate_letter_grade(59) == "B"
       assert calculate_letter_grade(50) == "B"
       assert calculate_letter_grade(49) == "C"
       assert calculate_letter_grade(40) == "C"
       assert calculate_letter_grade(39) == "D"
       assert calculate_letter_grade(33) == "D"
       assert calculate_letter_grade(32) == "F"
       assert calculate_letter_grade(0) == "F"
       print("All grading boundary assertions verified successfully.")

Loops (for, while)
~~~~~~~~~~~~~~~~~~

Iterate over collections with ``for`` loops, and perform indefinite iteration
with ``while`` loops:

.. code-block:: python

   # Iterating over ranges
   for index in range(1, 5):
       print(f"Step {index}")

   # Indexed iteration with enumerate
   services = ["nginx", "postgres", "redis"]
   for idx, service in enumerate(services, start=1):
       print(f"{idx}: {service}")

   # Parallel iteration with zip
   hosts = ["web1", "web2", "db1"]
   ips = ["10.0.0.1", "10.0.0.2", "10.0.0.3"]
   for host, ip in zip(hosts, ips):
       print(f"{host} -> {ip}")

   # Indefinite while loop with termination condition
   counter = 3
   while counter > 0:
       print(f"Countdown: {counter}")
       counter -= 1

Nested Loops & Loop Control (break, continue, pass)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control loop execution with ``break`` (immediate termination), ``continue``
(skip remaining statements in current iteration), and ``pass`` (syntactical no-op):

.. code-block:: python

   for number in range(10):
       if number % 2 == 0:
           continue  # Skip even numbers
       if number > 7:
           break     # Terminate loop
       print(f"Odd: {number}")

   # Loop else clause: executes ONLY if loop completes without encountering a break
   def find_target(items: list[int], target: int) -> bool:
       for item in items:
           if item == target:
               print(f"Found {target}")
               break
       else:
           print(f"{target} not found in collection")
           return False
       return True

   # The loop else clause is also the classic idiom for primality testing:
   def is_prime_check(number: int) -> bool:
       if number < 2:
           return False
       for divisor in range(2, int(number ** 0.5) + 1):
           if number % divisor == 0:
               break  # Factor found; not prime
       else:
           return True  # Completed loop without finding a factor
       return False

The ``for...else`` construct is particularly useful for search and verification
algorithms that terminate on the first counterexample. For comprehensive prime
number verification, streaming generators, and the Sieve of Eratosthenes, see
:ref:`python-prime-numbers`.

Functions – Defining & Calling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Functions encapsulate reusable logic with explicit parameters and return values:

.. code-block:: python

   def calculate_discount(price: float, percentage: float = 0.10) -> float:
       """Calculate the discounted price given a base price and percentage."""
       if price < 0 or percentage < 0:
           raise ValueError("Price and percentage must be non-negative")
       return price * (1.0 - percentage)

   final_price = calculate_discount(100.0, percentage=0.15)
   print(f"Final: ${final_price:.2f}")

Functions can also invoke themselves to decompose problems into self-similar
subproblems (recursion), such as calculating mathematical factorials. See
:ref:`python-factorial` for recursive, iterative, and built-in implementations,
and :ref:`dsa-recursion` for the complete call-stack execution model.

Function Arguments (``*args``, ``**kwargs``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Support flexible signatures using positional arguments, default arguments,
arbitrary positional arguments (``*args``), and arbitrary keyword arguments
(``**kwargs``):

.. code-block:: python

   def dispatch_request(action: str, *args: str, retry: bool = False, **kwargs: str) -> None:
       print(f"Action: {action}")
       print(f"Positional args: {args}")
       print(f"Retry flag: {retry}")
       print(f"Keyword options: {kwargs}")

   dispatch_request("deploy", "stage1", "stage2", retry=True, env="production", region="us-east-1")

.. warning::

   Never use mutable objects (such as ``[]`` or ``{}``) as default argument
   values. Defaults are evaluated once when the function is defined, causing
   state to persist across calls. Use ``None`` as a sentinel value instead.

Return Values & Scope (LEGB Rule)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Python resolves variable names using the LEGB hierarchy:
**L**\ ocal → **E**\ nclosing → **G**\ lobal → **B**\ uilt-in.

.. code-block:: python

   global_counter = 0

   def outer_function() -> None:
       enclosing_value = "Enclosing scope"

       def inner_function() -> None:
           nonlocal enclosing_value
           enclosing_value = "Modified by inner"
           print(enclosing_value)

       inner_function()
       print(enclosing_value)

   outer_function()

   # Multiple return values (packed as a tuple)
   def compute_stats(values: list[float]) -> tuple[float, float, float]:
       return min(values), sum(values) / len(values), max(values)

   minimum, average, maximum = compute_stats([10.0, 20.0, 30.0])

Lambda Functions & Map/Filter/Reduce
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Lambdas are small anonymous functions defined with ``lambda parameters: expression``.
Use functional utilities for element transformation and folding:

.. code-block:: python

   from functools import reduce

   numbers = [1, 2, 3, 4, 5]

   # Mapping and filtering
   squared = list(map(lambda x: x ** 2, numbers))        # [1, 4, 9, 16, 25]
   evens = list(filter(lambda x: x % 2 == 0, numbers))    # [2, 4]

   # Reduction: cumulative product
   product = reduce(lambda acc, x: acc * x, numbers)     # 120

   # Prefer list comprehensions for clarity in idiomatic Python
   squared_comp = [x ** 2 for x in numbers]
   evens_comp = [x for x in numbers if x % 2 == 0]

---

.. _python-stage-3-intermediate:

Stage 3: Intermediate Python
----------------------------

Stage 3 transitions into production-level Python: hash tables, comprehensions,
structured file I/O, robust error handling, and object-oriented architectures.

Dictionaries & Dictionary Methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A dictionary in Python stores data in key-value pairs where each key is unique,
hashable, and linked to a value. Dictionaries are mutable, insertion-ordered,
and map keys with :math:`O(1)` average lookup time. Create them using literal
curly braces ``{}`` or the ``dict()`` constructor:

.. code-block:: python

   # Define using literal curly braces or the dict() constructor
   info = {
       "name": "Shahed",
       "city": "Dhaka",
   }
   # or with keyword arguments
   info = dict(name="Shahed", city="Dhaka")

   config = {
       "host": "localhost",
       "port": 5432,
       "ssl": True,
   }

   # Safe lookup with defaults
   database = config.get("database", "production_db")

   # Iteration over keys, values, and items
   for key, value in config.items():
       print(f"{key} = {value}")

   # Dictionary merging (Python 3.9+)
   overrides = {"port": 5433, "debug": True}
   active_config = config | overrides

.. _python-generators:

List Comprehensions & Generators
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comprehensions provide concise syntax for creating collections. For list,
set, and dictionary comprehensions, including filtering and nested clauses,
see :ref:`python-comprehensions`. Generator expressions evaluate lazily, so
they can avoid building the full result list when a consumer can process
values one at a time:

.. code-block:: python

   # Generator expression (lazy streaming pipeline)
   large_sequence = (x ** 2 for x in range(10_000_000))
   first_value = next(large_sequence)  # Computes only the first item (0)

Modules & Importing Libraries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Organize code across multiple files and packages. See :ref:`python-modules-and-packages`
for comprehensive packaging standards, namespace isolation, and import mechanics:

.. code-block:: python

   # Import standard library modules
   import math
   from pathlib import Path
   import json as json_lib

   # Access imported functions
   root = math.isqrt(144)  # 12

File Handling (Read/Write)
~~~~~~~~~~~~~~~~~~~~~~~~~~

Always manage file handles using context managers (``with`` statements) to guarantee
deterministic file closure even if an exception occurs:

.. code-block:: python

   from pathlib import Path
   import json
   import csv

   data_file = Path("metrics.json")

   # Writing JSON data
   payload = {"service": "api", "latency_ms": 42.5, "status": "healthy"}
   with open(data_file, mode="w", encoding="utf-8") as f:
       json.dump(payload, f, indent=2)

   # Reading JSON data
   with open(data_file, mode="r", encoding="utf-8") as f:
       loaded_data = json.load(f)

   # Reading text line-by-line (memory-efficient streaming)
   log_file = Path("server.log")
   if log_file.exists():
       with open(log_file, mode="r", encoding="utf-8") as f:
           for line in f:
               if "ERROR" in line:
                   print(line.strip())

Error Handling with Try/Except
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Handle exceptions deliberately using the ``try`` / ``except`` / ``else`` /
``finally`` construct:

.. code-block:: python

   class ApplicationConfigError(Exception):
       """Custom domain exception for configuration errors."""
       pass

   def parse_port(port_str: str) -> int:
       try:
           port = int(port_str)
           if not (1 <= port <= 65535):
               raise ValueError("Port out of TCP range 1-65535")
       except ValueError as err:
           raise ApplicationConfigError(f"Invalid port configuration: {port_str}") from err
       else:
           print("Port successfully validated.")
           return port
       finally:
           print("Validation cycle completed.")

Classes & Objects (OOP Basics)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Classes bundle state (attributes) and behavior (methods) into reusable blueprints:

.. code-block:: python

   class ServiceEndpoint:
       # Class attribute (shared by all instances)
       protocol: str = "HTTPS"

       def __init__(self, name: str, host: str, port: int) -> None:
           # Instance attributes
           self.name = name
           self.host = host
           self.port = port
           self._is_active = True  # Non-public convention

       def get_url(self) -> str:
           return f"{self.protocol.lower()}://{self.host}:{self.port}"

       @classmethod
       def from_string(cls, endpoint_str: str) -> "ServiceEndpoint":
           name, host, port = endpoint_str.split(":")
           return cls(name, host, int(port))

       def __repr__(self) -> str:
           return f"ServiceEndpoint(name={self.name!r}, host={self.host!r}, port={self.port})"

Inheritance & Polymorphism
~~~~~~~~~~~~~~~~~~~~~~~~~~

Inheritance allows subclasses to specialize behavior from a base class.
Polymorphism enables uniform interfaces across distinct implementations:

.. code-block:: python

   from abc import ABC, abstractmethod

   class Notifier(ABC):
       """Abstract base class defining notification contract."""

       @abstractmethod
       def send(self, recipient: str, message: str) -> bool:
           pass

   class EmailNotifier(Notifier):
       def send(self, recipient: str, message: str) -> bool:
           print(f"Sending Email to {recipient}: {message}")
           return True

   class SlackNotifier(Notifier):
       def send(self, recipient: str, message: str) -> bool:
           print(f"Posting to Slack #{recipient}: {message}")
           return True

   # Polymorphic dispatch
   def notify_all(notifiers: list[Notifier], recipient: str, message: str) -> None:
       for notifier in notifiers:
           notifier.send(recipient, message)

---

.. _python-stage-4-advanced:

Stage 4: Advanced Concepts
--------------------------

Stage 4 covers the Python data model, metaprogramming, resource lifecycles,
dependency management, scientific packages, web APIs, and databases.

Iterators & Generators Deep Dive
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An iterable implements ``__iter__()``. An iterator implements ``__iter__()`` and
``__next__()``, raising ``StopIteration`` when exhausted. Use ``yield`` and
``yield from`` to build memory-efficient streaming pipelines:

.. code-block:: python

   from collections.abc import Generator

   def log_reader(lines: list[str]) -> Generator[str, None, None]:
       for line in lines:
           yield line.strip()

   def error_filter(log_stream: Generator[str, None, None]) -> Generator[str, None, None]:
       for record in log_stream:
           if "ERROR" in record:
               yield record

   raw_logs = [
       "2026-10-28 INFO Service started",
       "2026-10-28 ERROR DB connection timeout",
       "2026-10-28 INFO Request handled",
   ]

   pipeline = error_filter(log_reader(raw_logs))
   for error_event in pipeline:
       print("Alert:", error_event)

Decorators & Closures
~~~~~~~~~~~~~~~~~~~~~

A closure is a function that retains access to variables in its enclosing
lexical scope. Decorators wrap callable objects to transparently extend behavior:

.. code-block:: python

   import time
   import functools
   from typing import Callable, Any

   def measure_execution_time(func: Callable[..., Any]) -> Callable[..., Any]:
       @functools.wraps(func)
       def wrapper(*args: Any, **kwargs: Any) -> Any:
           start = time.perf_counter()
           result = func(*args, **kwargs)
           duration = time.perf_counter() - start
           print(f"{func.__name__} completed in {duration:.4f}s")
           return result
       return wrapper

   @measure_execution_time
   def process_heavy_batch(count: int) -> int:
       return sum(i * i for i in range(count))

   process_heavy_batch(500_000)

Context Managers & With Statement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Context managers manage resource lifecycles through the ``__enter__()`` and
``__exit__()`` methods, or via the ``contextlib`` generator decorator:

.. code-block:: python

   from contextlib import contextmanager
   import time
   from collections.abc import Generator

   @contextmanager
   def timer_context(label: str) -> Generator[None, None, None]:
       start = time.perf_counter()
       try:
           yield
       finally:
           elapsed = time.perf_counter() - start
           print(f"[{label}] Elapsed: {elapsed:.3f}s")

   with timer_context("Database Query Simulation"):
       time.sleep(0.05)

Virtual Environments & pip
~~~~~~~~~~~~~~~~~~~~~~~~~~

Isolate project dependencies to avoid library collisions across different tools:

.. code-block:: bash

   # Create a virtual environment named .venv
   python3 -m venv .venv

   # Activate the environment (macOS/Linux)
   source .venv/bin/activate

   # Activate the environment (Windows PowerShell)
   # .venv\Scripts\Activate.ps1

   # Install packages
   pip install requests pandas numpy

   # Export pinned dependencies
   pip freeze > requirements.txt

   # Install dependencies from manifest
   pip install -r requirements.txt

Working with Popular Libraries (NumPy & Pandas)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NumPy provides fast, vectorized multi-dimensional arrays (``ndarray``). Pandas
provides structured tabular data manipulation (``DataFrame`` and ``Series``):

.. code-block:: python

   import numpy as np
   import pandas as pd

   # NumPy vectorized array operations
   arr = np.array([10.0, 20.0, 30.0, 40.0])
   normalized = (arr - arr.mean()) / arr.std()

   # Pandas DataFrame creation and summary statistics
   data = {
       "service": ["auth", "billing", "catalog", "auth"],
       "latency_ms": [45, 120, 65, 52],
       "status": [200, 500, 200, 200],
   }
   df = pd.DataFrame(data)

   # Grouped aggregation
   summary = df.groupby("service")["latency_ms"].mean()
   print("Average latency per service:\n", summary)

API Requests & JSON Handling
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Interact with REST APIs using the ``urllib.request`` standard library or third-party
HTTP clients such as ``requests``:

.. code-block:: python

   import urllib.request
   import json

   url = "https://api.github.com/zen"
   headers = {"User-Agent": "PythonDocxClient/1.0"}

   request = urllib.request.Request(url, headers=headers)
   try:
       with urllib.request.urlopen(request, timeout=5) as response:
           if response.status == 200:
               quote = response.read().decode("utf-8")
               print("GitHub Zen:", quote)
   except urllib.error.URLError as err:
       print("Failed to reach endpoint:", err)

Working with Databases in Python (SQLite & MySQL)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Python includes built-in transactional SQL database support via ``sqlite3``.
Always use parameterized queries with ``?`` placeholders to prevent SQL
injection vulnerabilities:

.. code-block:: python

   import sqlite3
   from contextlib import closing

   # Connect to local database (or :memory: for temporary storage)
   with sqlite3.connect("app_data.db") as conn:
       with closing(conn.cursor()) as cursor:
           # Create schema
           cursor.execute("""
               CREATE TABLE IF NOT EXISTS audit_logs (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   event_name TEXT NOT NULL,
                   severity TEXT NOT NULL,
                   timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
               )
           """)

           # Parameterized insertion (protects against SQL injection)
           cursor.execute(
               "INSERT INTO audit_logs (event_name, severity) VALUES (?, ?)",
               ("USER_LOGIN", "INFO"),
           )
           conn.commit()

           # Query records
           cursor.execute("SELECT id, event_name, severity, timestamp FROM audit_logs")
           records = cursor.fetchall()
           for rec in records:
               print(rec)

---

.. _production-python:

Production Python
-----------------

Start with a function that implements one business rule, such as mapping a
validated support ticket to a queue. Keep parsing, HTTP calls, and database
writes in adapters around that function. Use functions and collections for
stateless transformations, and use classes where they give a dependency, state,
or lifecycle an explicit home.

.. figure:: assets/python-application-boundaries.svg
   :alt: A Python application's input adapter validates JSON or CSV. A typed
         core applies business rules and an output adapter handles HTTP and storage.
         Unit tests target the core and integration tests exercise the adapters.
   :align: center
   :width: 100%
   :class: topic-infographic

   The core can be tested with ordinary Python values. Adapter tests verify
   behavior at external boundaries.

* **Core and code quality.** Keep modules focused and names consistent. Use a
  shared formatter and lint configuration, add type hints to public functions,
  and run a static type checker where useful. Validate external inputs at
  runtime because Python's `type annotations
  <https://docs.python.org/3/library/typing.html>`__ are advisory. Catch
  specific exceptions and translate them where the caller can handle them.
* **Environment and configuration.** Use a virtual environment to isolate
  dependencies and a lock file or pinned requirements to reproduce installs.
  Load and validate environment-specific configuration at startup, with
  credentials supplied through the deployment environment. Review source and
  dependency changes together in :doc:`Git <../git/index>`.
* **Integration and verification.** Parse JSON or CSV into a known schema and
  set HTTP timeouts. Use an async HTTP client for concurrent I/O in an async
  service, and keep blocking calls off the event loop. Retry temporary failures
  only when the operation is safe to repeat. Write unit tests for the rules,
  integration tests for adapter failures, and structured logs with a request
  or job ID. Keep credentials and sensitive payloads out of logs. See
  :doc:`Integration Testing <../software_testing/integration_testing>` and
  :doc:`Backend Concurrency <../backend/concurrency>`.

.. _python-stage-5-projects:

Stage 5: Practical Projects
---------------------------

Stage 5 demonstrates end-to-end engineering practices: modular design, input
parsing, error tolerance, data transformation, and automated verification.

Mini Project: CLI Task Manager
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A complete, self-contained Command-Line Task Manager demonstrating dataclasses,
JSON persistence, command-line argument parsing, and structured error handling:

.. code-block:: python

   #!/usr/bin/env python3
   """CLI Task Manager Utility."""

   import argparse
   import json
   from pathlib import Path
   from dataclasses import dataclass, asdict
   import sys

   DATA_FILE = Path("tasks.json")

   @dataclass
   class Task:
       id: int
       title: str
       completed: bool = False

   def load_tasks() -> list[Task]:
       if not DATA_FILE.exists():
           return []
       try:
           with open(DATA_FILE, "r", encoding="utf-8") as f:
               raw_data = json.load(f)
               return [Task(**item) for item in raw_data]
       except (json.JSONDecodeError, KeyError):
           return []

   def save_tasks(tasks: list[Task]) -> None:
       with open(DATA_FILE, "w", encoding="utf-8") as f:
           json.dump([asdict(t) for t in tasks], f, indent=2)

   def add_task(title: str) -> None:
       tasks = load_tasks()
       next_id = max((t.id for t in tasks), default=0) + 1
       tasks.append(Task(id=next_id, title=title))
       save_tasks(tasks)
       print(f"Added task [{next_id}]: {title}")

   def list_tasks() -> None:
       tasks = load_tasks()
       if not tasks:
           print("No tasks recorded.")
           return
       for task in tasks:
           status = "[x]" if task.completed else "[ ]"
           print(f"{status} {task.id}: {task.title}")

   def complete_task(task_id: int) -> None:
       tasks = load_tasks()
       for task in tasks:
           if task.id == task_id:
               task.completed = True
               save_tasks(tasks)
               print(f"Completed task [{task_id}]")
               return
       print(f"Task ID [{task_id}] not found.", file=sys.stderr)

   def main() -> None:
       parser = argparse.ArgumentParser(description="CLI Task Manager")
       subparsers = parser.add_subparsers(dest="command", required=True)

       add_parser = subparsers.add_parser("add", help="Add a task")
       add_parser.add_argument("title", type=str, help="Task title")

       subparsers.add_parser("list", help="List all tasks")

       done_parser = subparsers.add_parser("done", help="Complete a task")
       done_parser.add_argument("id", type=int, help="Task ID")

       args = parser.parse_args()
       if args.command == "add":
           add_task(args.title)
       elif args.command == "list":
           list_tasks()
       elif args.command == "done":
           complete_task(args.id)

   if __name__ == "__main__":
       main()

Data Project: ETL Pipeline and Web Scraper
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A structured web data extraction and transformation pipeline demonstrating HTTP
client headers, structured parsing, validation, and CSV export:

.. code-block:: python

   #!/usr/bin/env python3
   """Automated Data Extraction and Reporting Pipeline."""

   import csv
   import json
   from pathlib import Path
   import urllib.request
   import sys

   OUTPUT_CSV = Path("report_summary.csv")

   def fetch_sample_metrics() -> list[dict]:
       """Simulate fetching remote JSON telemetry from a service endpoint."""
       # Sample telemetry fixture
       return [
           {"endpoint": "/api/v1/users", "status": 200, "latency_ms": 35.4},
           {"endpoint": "/api/v1/auth", "status": 200, "latency_ms": 78.1},
           {"endpoint": "/api/v1/payment", "status": 500, "latency_ms": 210.5},
           {"endpoint": "/api/v1/users", "status": 200, "latency_ms": 42.0},
           {"endpoint": "/api/v1/orders", "status": 200, "latency_ms": 89.2},
       ]

   def transform_metrics(records: list[dict]) -> list[dict]:
       """Aggregate latency and error counts per endpoint."""
       aggregated: dict[str, dict] = {}
       for rec in records:
           ep = rec["endpoint"]
           if ep not in aggregated:
               aggregated[ep] = {"endpoint": ep, "count": 0, "total_ms": 0.0, "errors": 0}
           aggregated[ep]["count"] += 1
           aggregated[ep]["total_ms"] += rec["latency_ms"]
           if rec["status"] >= 400:
               aggregated[ep]["errors"] += 1

       # Produce normalized results
       results = []
       for ep, data in aggregated.items():
           avg_latency = round(data["total_ms"] / data["count"], 2)
           results.append({
               "endpoint": ep,
               "total_calls": data["count"],
               "avg_latency_ms": avg_latency,
               "error_count": data["errors"],
           })
       return results

   def export_to_csv(data: list[dict], target_path: Path) -> None:
       """Write summary table to CSV file."""
       if not data:
           return
       fieldnames = ["endpoint", "total_calls", "avg_latency_ms", "error_count"]
       with open(target_path, mode="w", newline="", encoding="utf-8") as f:
           writer = csv.DictWriter(f, fieldnames=fieldnames)
           writer.writeheader()
           writer.writerows(data)
       print(f"Exported metrics report to {target_path}")

   def main() -> None:
       print("Starting ETL pipeline...")
       raw = fetch_sample_metrics()
       summarized = transform_metrics(raw)
       export_to_csv(summarized, OUTPUT_CSV)
       print("Pipeline finished successfully.")

   if __name__ == "__main__":
       main()

---

Core Language Reference & Patterns
----------------------------------

Functions
~~~~~~~~~

A function is a reusable block of code that performs one focused task. Good
functions make programs easier to read, test, and reuse.

.. code-block:: python

   def calculate_total(price: float, quantity: int, tax_rate: float = 0.0) -> float:
       subtotal = price * quantity
       return subtotal + (subtotal * tax_rate)

   total = calculate_total(25.0, 2, tax_rate=0.08)
   print(total)

Prefer function names that describe the result or action. Keep side effects,
such as file writes or network calls, obvious from the name or surrounding
code.

Common function patterns:

- Use positional arguments for required values.
- Use keyword arguments for optional values that need clarity.
- Return data instead of printing when another part of the program needs the
  result.
- Keep the function small enough that its input, output, and failure cases are
  easy to see.

Arbitrary Arguments (``*args`` and ``**kwargs``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Python allows functions to accept an arbitrary number of arguments using ``*args`` and ``**kwargs``.

- ``*args`` allows a function to accept any number of positional arguments. The arguments are stored as a tuple.
- ``**kwargs`` allows a function to accept any number of keyword arguments. The arguments are stored as a dictionary.

.. code-block:: python

   def add(*args):
       # args is a tuple, e.g. (10, 20, 30, 40)
       return sum(args)

   def student(**kwargs):
       # kwargs is a dict, e.g. {'name': 'Kiran', 'age': 21}
       for key, value in kwargs.items():
           print(f"{key}: {value}")

You can use both in the same function. When used together, ``*args`` must come before ``**kwargs``.

.. code-block:: python

   def demo(*args, **kwargs):
       print("Positional arguments:", args)
       print("Keyword arguments:", kwargs)

   demo(10, 20, name="Kiran", city="Chennai")

Classes
~~~~~~~

A class defines a reusable blueprint for objects that combine related data and
behavior.

.. code-block:: python

   class BankAccount:
       def __init__(self, owner: str, balance: float = 0.0) -> None:
           self.owner = owner
           self.balance = balance

       def deposit(self, amount: float) -> None:
           if amount <= 0:
               raise ValueError("Deposit amount must be positive")
           self.balance += amount

       def withdraw(self, amount: float) -> None:
           if amount <= 0:
               raise ValueError("Withdrawal amount must be positive")
           if amount > self.balance:
               raise ValueError("Insufficient balance")
           self.balance -= amount

   account = BankAccount("Asha", 100.0)
   account.deposit(50.0)
   account.withdraw(25.0)
   print(account.balance)

Use classes when state and behavior naturally belong together. For simple data
containers, consider ``dataclasses.dataclass`` before writing boilerplate
methods manually.

Special Methods
^^^^^^^^^^^^^^^

Special methods connect a class to Python's built-in operations. Two common
ones handle initialization and readable text:

* ``__init__(self, ...)`` initializes an instance after Python creates it.
  It commonly assigns attributes from the arguments and must return ``None``.
  The ``__new__`` method creates the instance; most classes do not need to
  define it.
* ``__str__(self)`` returns a user-friendly string. Python calls it for
  ``str(obj)`` and ``print(obj)``, and its result must be a string.
* ``__repr__(self)`` provides a developer-focused representation, usually for
  debugging. If a class defines ``__repr__`` but not ``__str__``, ``str(obj)``
  uses that representation; otherwise the inherited default representation is
  used.

.. code-block:: python

   class Student:
       def __init__(self, name: str, age: int) -> None:
           self.name = name
           self.age = age

       def __str__(self) -> str:
           return f"Student(name={self.name}, age={self.age})"

       def __repr__(self) -> str:
           return f"Student(name={self.name!r}, age={self.age!r})"

   student = Student("Vishal", 22)
   print(student)       # Student(name=Vishal, age=22)
   print(repr(student)) # Student(name='Vishal', age=22)

``__init__`` is an initializer rather than the method that creates the
instance: Python calls it after ``__new__`` returns the new object. See the
`Python data model documentation
<https://docs.python.org/3/reference/datamodel.html#object.__init__>`__ for
the full special-method behavior.

---

.. _python-language-quick-reference:

Python Syntax & Language Quick Reference
----------------------------------------

A fast-lookup syntax cheat sheet and practical reference summarizing essential
Python syntax, foundational primitives, collection data types, control flow,
functions, comprehensions, file I/O, error handling, and object-oriented
patterns.

.. list-table:: Python Core Syntax Cheat Sheet
   :header-rows: 1
   :widths: 22 42 36

   * - Topic
     - Syntax / Example
     - Primary Use / Behavior
   * - **Variables**
     - ``x = 10``
     - Dynamic object reference binding; concurrent swap: ``a, b = b, a``.
   * - **Data Types**
     - ``int``, ``float``, ``str``, ``bool``, ``list``, ``dict``, ``set``, ``tuple``
     - Core scalar primitives and built-in collection types.
   * - **List**
     - ``nums = [1, 2, 3]``
     - Ordered, mutable sequence; indexing, slicing, and dynamic resizing.
   * - **Tuple**
     - ``t = (1, 2, 3)``
     - Ordered, immutable sequence; fixed records and sequence unpacking.
   * - **Set**
     - ``s = {1, 2, 3}``
     - Unordered collection of unique items; :math:`O(1)` membership and set algebra.
   * - **Dictionary**
     - ``d = {"key": "value"}``
     - Key-value hash mapping; fast key lookup and insertion-order preservation.
   * - **If / Elif / Else**
     - ``if x > 0: ... elif x == 0: ... else: ...``
     - Conditional execution flow and inline ternary expressions.
   * - **For Loop**
     - ``for i in range(5): ...``
     - Definite iteration over sequences, collections, and generator ranges.
   * - **While Loop**
     - ``while condition: ...``
     - Indefinite iteration guarded by a boolean predicate.
   * - **Functions**
     - ``def add(a, b): return a + b``
     - Reusable logic blocks with explicit parameters and return values.
   * - **Lambda**
     - ``square = lambda x: x ** 2``
     - Small anonymous inline function returning a single expression.
   * - **List Comprehension**
     - ``squares = [x ** 2 for x in nums]``
     - Concise declarative transformation and filtering of collections.
   * - **Exception Handling**
     - ``try: ... except Exception as e: ...``
     - Gracefully traps runtime faults; guarantees cleanup via ``finally``.
   * - **\*args / \*\*kwargs**
     - ``def func(*args, **kwargs): ...``
     - Accepts arbitrary positional tuples and keyword dictionaries.
   * - **Classes**
     - ``class Person: def __init__(self, name): self.name = name``
     - Object-oriented blueprint encapsulating state and methods.
   * - **Modules**
     - ``import math``, ``from datetime import datetime``
     - Partitions code across namespaces and reusable files.
   * - **map()**
     - ``list(map(int, ["1", "2", "3"]))``
     - Applies a callable to every element of an iterable.
   * - **filter()**
     - ``list(filter(lambda x: x > 0, nums))``
     - Extracts elements where a predicate function evaluates to ``True``.
   * - **zip()**
     - ``list(zip([1, 2], ["a", "b"]))``
     - Pairs corresponding elements from multiple iterables in parallel.
   * - **File Handling**
     - ``with open("file.txt", "r") as f: data = f.read()``
     - Safe context-managed file I/O with deterministic stream closure.
   * - **Virtual Environment**
     - ``python -m venv venv``
     - Isolated sandbox for project dependencies and CLI binaries.

Basic Syntax, Variables & I/O
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In Python, variables are dynamically typed references bound to objects in
memory. Text output is written with ``print()``, runtime data types are inspected
with ``type()``, and user input is captured as a string using ``input()``.
Multiple variables can be assigned or swapped concurrently without needing a
temporary variable.

.. code-block:: python

   # Console output
   print("Hello World!")     # Print output to stdout

   # Variable assignment & type inspection
   x = 10                    # Variable assignment
   print(type(x))            # Get the type of a variable: <class 'int'>

   # Taking user input (always returns a string)
   user_val = input("Enter value: ")

   # Swapping variable values without a temporary variable
   a = 5
   b = 3
   a, b = b, a
   print(a, b)               # Output: 3 5

Type Conversion (Casting)
~~~~~~~~~~~~~~~~~~~~~~~~~

Type conversion creates a value of another type. In Python, call a built-in
type such as ``int``, ``float``, ``str``, or ``bool`` to request an explicit
conversion. This is useful when working with text input, formatting values, or
passing data to code that expects a particular type. For the underlying idea of
values and types, see :doc:`Fundamentals of Programming <fundamentals>`.

Common conversions:

.. list-table:: Common Python type conversions
   :header-rows: 1
   :widths: 18 35 47

   * - Function
     - Result
     - Example
   * - ``int(value)``
     - An integer.
     - ``int("10")`` is ``10``. A float is truncated toward zero, so
       ``int(3.9)`` is ``3``.
   * - ``float(value)``
     - A floating-point number.
     - ``float("3.14")`` is ``3.14``.
   * - ``str(value)``
     - A string representation of the value.
     - ``str(25)`` is ``"25"``.
   * - ``bool(value)``
     - A truth value.
     - Zero, ``None``, ``False``, and empty collections become ``False``;
       most other values become ``True``.

Because ``input()`` returns text, convert a numeric response before doing
arithmetic:

.. code-block:: python

   age_text = "21"
   age = int(age_text)

   price_text = "3.14"
   price = float(price_text)

   count = 25
   count_text = str(count)

   has_items = bool(0)

   print(age, price, count_text, has_items)
   # 21 3.14 25 False

These calls return converted values; they do not change the original value.
Assign the result to a name when you want to use it later. Text that does not
match the requested numeric type, such as ``int("hello")`` or ``int("3.14")``,
raises ``ValueError``. Also, ``bool()`` checks whether a value is truthy rather
than parsing words: even ``bool("False")`` is ``True`` because the string is
not empty.

Strings & String Methods
~~~~~~~~~~~~~~~~~~~~~~~~

A string is an immutable sequence of Unicode characters surrounded by either
single (``'...'``) or double (``"..."``) quotes. Common operations include case
transformations, splitting, replacing substrings, and slicing:

.. code-block:: python

   s = "Python"

   # Case transformations
   print(s.lower())          # "python" (to lowercase)
   print(s.upper())          # "PYTHON" (to uppercase)

   # Splitting and replacing
   print(s.split(" "))       # ['Python'] (split string by delimiter)
   print(s.replace("Py", "My"))  # "Mython" (replace matching substring)

   # Reversing a string with step slice
   reversed_str = s[::-1]    # "nohtyP"

Data Types Overview
~~~~~~~~~~~~~~~~~~~

Python includes four core built-in collection data types:

.. list-table:: Foundational Python Collection Data Types
   :header-rows: 1
   :widths: 16 18 16 50

   * - Data Type
     - Syntax
     - Mutability
     - Primary Characteristics
   * - **List**
     - ``[1, 2, 3]``
     - Mutable
     - Ordered sequence; supports duplicates and index-based manipulation.
   * - **Tuple**
     - ``(1, 2, 3)``
     - Immutable
     - Ordered sequence; fixed records and hashable dictionary keys.
   * - **Set**
     - ``{1, 2, 3}``
     - Mutable
     - Unordered collection of unique items; optimized membership tests.
   * - **Dictionary**
     - ``{"key": "value"}``
     - Mutable
     - Key-value mappings; unique hashable keys linked to arbitrary values.

.. code-block:: python

   my_list = [1, 2, 3]         # List: ordered, mutable sequence
   my_tuple = (1, 2, 3)        # Tuple: ordered, immutable sequence
   my_set = {1, 2, 3}          # Set: unordered, unique elements
   my_dict = {"key": "value"}  # Dictionary: key-value mapping

.. _python-lists:

Lists
~~~~~

A list is an ordered, mutable sequence that holds zero or more items. Create
one with square brackets; lists can contain mixed types or nested lists, though
keeping related items in a consistent shape usually makes code easier to use:

.. code-block:: python

   # Core list operations
   nums = [1, 2, 3]
   nums.append(4)         # Add element to end -> [1, 2, 3, 4]
   nums.remove(2)         # Remove element by value -> [1, 3, 4]
   print(nums[0])         # 1 (access by index)
   print(nums[-1])        # 4 (access last element)
   print(nums[::-1])      # [4, 3, 1] (reverse list)

.. code-block:: python

   empty = []
   numbers = [10, 20, 30, 40, 50]
   mixed = ["hi", 10, 3.14, True]
   nested = [1, [2, 3], "python"]

Indexes start at zero. Negative indexes count from the end, and nested lists
use one index for each level:

.. code-block:: python

   numbers[0]       # 10
   numbers[2]       # 30
   numbers[-1]      # 50
   nested[1][0]     # 2

Assign to an index to replace an item. An index outside the list raises
``IndexError``:

.. code-block:: python

   numbers[1] = 99
   print(numbers)   # [10, 99, 30, 40, 50]

Use ``append`` for one item at the end, ``extend`` for items from an iterable,
and ``insert`` to place one item before a given index:

.. code-block:: python

   values = [10, 20, 30, 40, 50]
   values.append(60)
   values.extend([70, 80])
   values.insert(2, 25)
   print(values)    # [10, 20, 25, 30, 40, 50, 60, 70, 80]

Remove by value with ``remove``; it removes the first matching item and raises
``ValueError`` if the value is absent. ``pop`` removes and returns an item by
index; with no index it returns the last item. ``del`` removes by index:

.. code-block:: python

   items = ["pen", "book", "pen"]
   items.remove("pen")
   last = items.pop()       # "pen"
   first = items.pop(0)     # "book"

``pop`` raises ``IndexError`` for an empty list or an invalid index. Methods
such as ``append``, ``extend``, ``insert``, and ``remove`` change the existing
list in place and return ``None``. Call them as separate statements. For
indexing ranges, see :ref:`sequence slicing <python-sequence-slicing>` below.

Insertions and removals near the beginning or middle shift later items. For a
queue with frequent operations at both ends, use
`collections.deque <https://docs.python.org/3/library/collections.html#collections.deque>`__.

.. _python-tuples:

Tuples
~~~~~~

A tuple is an ordered, immutable sequence. Create tuples with parentheses ``()``
or a trailing comma for single-item tuples. Because tuples cannot be modified
after creation, they guarantee data integrity for fixed records, multi-value
function returns, and hashable dictionary keys:

.. code-block:: python

   # Empty Tuple
   tup = ()

   # Tuple having integers
   int_tup = (1, 2, 3, 4, 5, 6, 7)

   # Tuple having Strings
   str_tup = ("a", "e", "i", "o", "u")

   # Tuple with mixed datatypes
   mixed_tup = (1, 2, 3, 4, 5, 6, "python", 3.14)

   # Tuple of strings and list
   new_tup = ("python", [1, 2, 3, 4, 5, 6])

   # Tuple inside another tuple / nested tuple
   nested_tup = ((1, 2, 3, 4), (5, 6, 7))

   # Tuple with single element
   tup2 = (1,)

.. code-block:: python

   t = (1, 2, 3)

   # Accessing elements and length
   print(t[0])            # 1 (zero-based index)
   print(t[-1])           # 3 (last element)
   print(len(t))          # 3 (length of tuple)

   # Single-element tuple requires a trailing comma
   single = (42,)         # Without comma, (42) evaluates to an integer

   # Sequence unpacking
   x, y, z = t
   print(x, y, z)         # 1 2 3

   # Extended unpacking with wildcard
   head, *tail = t
   print(head, tail)      # 1 [2, 3]

Because a tuple is immutable, assigning to an index (such as ``t[0] = 99``)
raises a ``TypeError``. However, if a tuple contains a mutable object such as a
list (like ``new_tup`` above), that nested object can still be modified in place:

.. code-block:: python

   # Modifying a mutable list element inside an immutable tuple
   new_tup[1].append(7)
   print(new_tup)         # ('python', [1, 2, 3, 4, 5, 6, 7])

.. _python-sets:

Sets
~~~~

A set is an unordered collection of unique, hashable items defined with curly
braces ``{}`` (use ``set()`` to initialize an empty set, as ``{}`` creates an
empty dictionary). Sets provide fast :math:`O(1)` membership testing and
standard mathematical set algebra:

.. code-block:: python

   s = {1, 2, 3}

   # Adding and removing elements
   s.add(4)               # Add element -> {1, 2, 3, 4}
   s.remove(2)            # Remove element -> {1, 3, 4} (raises KeyError if absent)
   s.discard(99)          # Safe removal without raising KeyError

   # Fast deduplication of sequences
   raw_nums = [1, 2, 2, 3, 3, 4]
   unique_nums = set(raw_nums)  # {1, 2, 3, 4}

   # Mathematical set operations
   a = {1, 2, 3}
   b = {3, 4, 5}
   print(a | b)           # Union -> {1, 2, 3, 4, 5} (or a.union(b))
   print(a & b)           # Intersection -> {3} (or a.intersection(b))
   print(a - b)           # Difference -> {1, 2} (or a.difference(b))
   print(a ^ b)           # Symmetric difference -> {1, 2, 4, 5}

.. _python-dictionaries:

Dictionaries
~~~~~~~~~~~~

A dictionary stores data in key-value pairs where each key must be unique and
hashable. Dictionaries are mutable, insertion-ordered, and optimized for fast
:math:`O(1)` key lookup:

.. code-block:: python

   # Creating a dictionary using curly braces {} or dict()
   d = {"key": "value"}
   info = {"name": "Shahed", "city": "Dhaka"}
   info_alt = dict(name="Shahed", city="Dhaka")

   # Accessing and modifying values
   print(d["key"])        # "value" (raises KeyError if key is missing)
   print(d.get("missing", "default"))  # "default" (safe lookup)

   # Adding or updating pairs
   d["new_key"] = 42
   d.update({"status": "active", "level": 1})

   # Iteration views
   print(d.keys())        # dict_keys(['key', 'new_key', 'status', 'level'])
   print(d.values())      # dict_values(['value', 42, 'active', 1])
   print(d.items())       # dict_items([('key', 'value'), ...])

   # Iterating over key-value pairs
   for k, v in d.items():
       print(f"{k} => {v}")

Conditionals
~~~~~~~~~~~~

Control program execution flow using ``if``, ``elif``, and ``else`` conditional
branching:

.. code-block:: python

   x = 10

   if x > 0:
       print("Positive")       # If-condition
   elif x == 0:
       print("Zero")           # Else-if condition
   else:
       print("Negative")       # Else fallback

   # Conditional expression (ternary operator)
   status = "Admin" if x > 5 else "User"

For an applied interactive example tracing multiway conditional branching,
short-circuit evaluation, and academic grading logic, see
:ref:`python-grade-calculation-multiway-branching`.

Loops
~~~~~

Iterate over collections with counted ``for`` loops, or execute repeating logic
while a condition remains true with ``while`` loops:

.. code-block:: python

   # For loop over a range
   for i in range(5):
       print(i)  # Prints 0 through 4

   # While loop with counter decrement
   count = 3
   while count > 0:
       print(count)
       count -= 1

   # Loop control: break (terminate), continue (skip iteration), pass (placeholder)
   for num in range(6):
       if num == 2:
           continue  # Skip 2
       if num == 5:
           break     # Stop loop
       print(num)

Defining and Calling Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Functions bundle reusable logic with clear inputs and return values. Define a
function with ``def`` and return results using ``return``:

.. code-block:: python

   def add(a: int, b: int) -> int:
       """Return the arithmetic sum of two numbers."""
       return a + b

   # Call function
   result = add(3, 7)
   print(result)          # 10

Function Arguments (``*args`` and ``**kwargs``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Support flexible, variable-arity function signatures using arbitrary positional
arguments (``*args``) and arbitrary keyword arguments (``**kwargs``):

.. code-block:: python

   def func(*args, **kwargs):
       """Accept arbitrary positional and keyword arguments."""
       print("Positional args tuple:", args)
       print("Keyword args dict:", kwargs)

   func(1, 2, 3, status="ok", timeout=30)
   # Positional args tuple: (1, 2, 3)
   # Keyword args dict: {'status': 'ok', 'timeout': 30}

   # Unpacking arguments at call-site
   nums = [10, 20]
   params = {"status": "pending"}
   func(*nums, **params)

Lambda Functions
~~~~~~~~~~~~~~~~

A ``lambda`` expression creates a small anonymous function using the form
``lambda parameters: expression``. It can accept zero or more arguments, but
its body must evaluate to a single expression that is returned implicitly:

.. code-block:: python

   # Anonymous single-expression function
   square = lambda x: x ** 2
   print(square(5))       # 25

   # Common use: inline sorting keys
   users = [("Alice", 28), ("Bob", 22), ("Charlie", 35)]
   by_age = sorted(users, key=lambda user: user[1])
   print(by_age)          # [('Bob', 22), ('Alice', 28), ('Charlie', 35)]

.. _python-comprehensions:

Comprehensions
~~~~~~~~~~~~~~

A list comprehension constructs a new list by evaluating an expression for
each item from an iterable. An optional trailing ``if`` clause keeps only
items that satisfy a condition.

.. figure:: assets/python-list-comprehension-flow.svg
   :alt: A trace of a list comprehension using range(6). The condition keeps
         0, 2, and 4; the expression squares those values; the resulting list
         is [0, 4, 16]. Odd values are skipped before the expression is applied.
   :align: center
   :width: 100%
   :class: topic-infographic

   A trailing condition filters items before the expression adds their results
   to the new list.

The general form is:

.. code-block:: python

   [expression for item in iterable if condition]

The ``if condition`` part is optional. The expression determines each value
in the new list, ``item`` takes each value from the iterable, and the trailing
condition filters items before the expression is evaluated for them. For
example:

.. code-block:: python

   squares = [x ** 2 for x in range(6)]
   even_squares = [x ** 2 for x in range(6) if x % 2 == 0]

   print(squares)       # [0, 1, 4, 9, 16, 25]
   print(even_squares)  # [0, 4, 16]

Use a trailing ``if`` to exclude items. Use a conditional expression before
``for`` when every item should produce a value, chosen by a condition:

.. code-block:: python

   evens = [x for x in range(10) if x % 2 == 0]
   labels = ["Even" if x % 2 == 0 else "Odd" for x in range(5)]

   print(evens)   # [0, 2, 4, 6, 8]
   print(labels)  # ['Even', 'Odd', 'Even', 'Odd', 'Even']

In the first example, the trailing ``if`` removes odd numbers. In the second,
the conditional expression selects a label for every number, so the result
has the same number of items as the input iterable.

Multiple ``for`` clauses behave like nested loops written from left to right:

.. code-block:: python

   pairs = [(x, y) for x in [1, 2] for y in [3, 4]]
   print(pairs)  # [(1, 3), (1, 4), (2, 3), (2, 4)]

The order and nesting match these loops:

.. code-block:: python

   pairs = []
   for x in [1, 2]:
       for y in [3, 4]:
           pairs.append((x, y))

Set and dictionary comprehensions use the same iteration and filtering
structure, with braces and a set value or ``key: value`` pair respectively:

.. code-block:: python

   nums = [1, 2, 3, 4, 5]
   unique_mods = {x % 3 for x in nums}
   cube_map = {x: x ** 3 for x in nums}

   print(sorted(unique_mods))  # [0, 1, 2]
   print(cube_map)             # {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}

Prefer a comprehension when its transformation and conditions are easy to
understand at a glance. Use a regular loop when several branches, deeply
nested clauses, or side effects make the comprehension hard to read. A list
comprehension builds the whole list immediately; use a generator expression
when values can be consumed one at a time. See :ref:`python-generators`.

Functional Built-ins (map, filter, zip)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Python provides built-in functional utilities for sequence transformation,
predicate filtering, and synchronized iteration:

.. code-block:: python

   nums = [-2, -1, 0, 1, 2]

   # map(): apply a callable to every element in an iterable
   parsed = list(map(int, ["1", "2", "3"]))
   print(parsed)          # [1, 2, 3]

   # filter(): select elements where predicate evaluates to True
   positives = list(filter(lambda x: x > 0, nums))
   print(positives)       # [1, 2]

   # zip(): iterate over multiple iterables in parallel, pairing elements
   letters = ["a", "b", "c"]
   paired = list(zip([1, 2, 3], letters))
   print(paired)          # [(1, 'a'), (2, 'b'), (3, 'c')]

   # Unzipping paired sequences with the '*' operator
   numbers, chars = zip(*paired)
   print(numbers)         # (1, 2, 3)
   print(chars)           # ('a', 'b', 'c')

Exception Handling
~~~~~~~~~~~~~~~~~~

Handle runtime errors gracefully using ``try``, ``except``, ``else``, and
``finally`` blocks:

.. code-block:: python

   try:
       result = 10 / 2
   except ZeroDivisionError as err:
       print("Handled division by zero:", err)
   except (ValueError, TypeError) as err:
       print("Invalid input:", err)
   else:
       print("Calculation succeeded:", result)  # Executes if no exception occurred
   finally:
       print("Cleanup routine executed.")       # Always runs

   # Raising exceptions explicitly
   def validate_positive(n: int) -> None:
       if n < 0:
           raise ValueError(f"Value must be non-negative; got {n}")

Classes and Objects
~~~~~~~~~~~~~~~~~~~

Classes bundle instance attributes (state) and methods (behavior) into a
reusable blueprint:

.. code-block:: python

   class Person:
       def __init__(self, name: str) -> None:
           self.name = name            # Instance attribute

       def greet(self) -> str:
           """Return greeting message."""
           return f"Hello, {self.name}!"

   # Instantiating objects and invoking methods
   p = Person("Shahed")
   print(p.name)                       # "Shahed"
   print(p.greet())                    # "Hello, Shahed!"

Modules and Importing
~~~~~~~~~~~~~~~~~~~~~

Organize and partition reusable code across files. A Python file is a module,
and a directory containing modules is a package:

.. code-block:: python

   # Standard library imports
   import math
   from datetime import datetime

   print(math.sqrt(16))                # 4.0
   print(datetime.now().year)

   # Aliased imports
   import json as json_lib

   # Script execution entrypoint guard
   if __name__ == "__main__":
       print("Executed directly as standalone script")

File Handling
~~~~~~~~~~~~~

Always manage file handles using context managers (the ``with`` statement) to
ensure the file stream is deterministically closed even when exceptions occur:

.. code-block:: python

   # Writing to a text file
   with open("file.txt", "w", encoding="utf-8") as f:
       f.write("Python syntax reference\n")

   # Reading from a text file
   with open("file.txt", "r", encoding="utf-8") as f:
       data = f.read()                 # Read complete content
       print(data)

   # Reading line-by-line (memory-efficient for large files)
   with open("file.txt", "r", encoding="utf-8") as f:
       for line in f:
           print(line.strip())

Virtual Environments
~~~~~~~~~~~~~~~~~~~~

Virtual environments create isolated Python runtime sandboxes with independent
site-packages and CLI entrypoints, preventing dependency conflicts between
projects:

.. code-block:: bash

   # 1. Create a virtual environment named 'venv'
   python -m venv venv

   # 2. Activate the virtual environment
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows (PowerShell):
   venv\Scripts\Activate.ps1
   # On Windows (Command Prompt):
   venv\Scripts\activate.bat

   # 3. Install project dependencies inside the active environment
   pip install requests pytest

   # 4. Export exact pinned dependencies
   pip freeze > requirements.txt

   # 5. Deactivate environment when finished
   deactivate

.. _python-algorithmic-patterns:

Algorithmic Patterns and Deep Collection References
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Useful List Patterns
^^^^^^^^^^^^^^^^^^^^

Reverse a list without changing the original by taking a reversed slice. The
slice is a shallow copy, so nested objects are still shared:

.. code-block:: python

   numbers = [1, 2, 3, 4, 5]
   reversed_copy = numbers[::-1]
   print(reversed_copy)  # [5, 4, 3, 2, 1]
   print(numbers)        # [1, 2, 3, 4, 5]

To remove duplicates while keeping the first occurrence order, use
``dict.fromkeys()`` when all elements are hashable. For unhashable elements
such as lists or dictionaries, use an explicit equality-based loop instead.

.. code-block:: python

   numbers = [1, 2, 2, 3, 4, 4, 5]
   unique = list(dict.fromkeys(numbers))
   print(unique)  # [1, 2, 3, 4, 5]

Use ``+`` or iterable unpacking to create a merged list; use ``extend()`` to
append another list's items to an existing list in place:

.. code-block:: python

   first = [1, 2, 3]
   second = [4, 5, 6]
   merged = first + second
   also_merged = [*first, *second]
   first.extend(second)  # Changes first; returns None.

For numeric lists, ``min()``, ``max()``, and ``sum()`` return the smallest,
largest, and total values. ``min()`` and ``max()`` raise ``ValueError`` for an
empty iterable; ``sum()`` of an empty iterable is ``0``.

Use a list comprehension to filter and transform items in one readable
expression:

.. code-block:: python

   numbers = [1, 2, 3, 4, 5, 6]
   even_squares = [number ** 2 for number in numbers if number % 2 == 0]
   print(even_squares)  # [4, 16, 36]

Accessing Collection Elements
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Lists and tuples are ordered sequences, so they support zero-based indexes,
negative indexes from the end, and slices. Lists can be changed in place;
tuples cannot. See :ref:`sequence slicing <python-sequence-slicing>` for slice
boundaries and steps.

.. code-block:: python

   colors = ("red", "green", "blue")

   print(colors[1])       # green
   print(colors[-1])      # blue
   print(colors[:2])      # ('red', 'green')

Sets contain unique values but have no positional indexes or slices. Use a
membership test to check for a value, or loop over the set. Set iteration order
is not a selection or sorting guarantee, so do not use ``list(my_set)[0]`` to
choose a meaningful first item. Sort values first when a stable, comparable
order is needed:

.. code-block:: python

   languages = {"Python", "Rust", "Go"}

   if "Python" in languages:
       print("Python is included")

   for language in sorted(languages):
       print(language)

Dictionaries map keys to values. Access a value with its key; a numeric key is
still a key, not a positional index. Direct lookup raises ``KeyError`` when a
key is missing, while ``get`` returns ``None`` by default or a supplied
fallback:

.. code-block:: python

   student = {
       "name": "Anil",
       "age": 18,
       "course": "BSc (CA & IT)",
   }

   print(student["name"])                       # Anil
   print(student.get("course"))                 # BSc (CA & IT)
   print(student.get("email", "not provided"))  # not provided

Iterating over a dictionary yields its keys. Use ``items()`` when both each
key and its value are needed:

.. code-block:: python

   for key, value in student.items():
       print(key, value)

.. _python-mutability:

Mutable and Immutable Objects
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Mutable objects can change in place. Dictionaries, sets, and most class
instances are mutable. Immutable objects cannot change after creation;
integers, floats, booleans, strings, bytes, frozensets, and tuples are common
examples.

.. code-block:: python

   names = ["Asha", "Rafi"]
   names.append("Mina")          # Changes the existing list.

   greeting = "hello"
   greeting = greeting.upper()  # Binds a new string to the name.

A tuple is immutable, but it may contain a mutable object. Set elements and
dictionary keys must be hashable, which normally excludes mutable containers
such as lists and sets.

.. _python-common-beginner-mistakes:

Common Beginner Mistakes
^^^^^^^^^^^^^^^^^^^^^^^^

These errors are easy to make while learning Python:

1. **Forgetting quotes around strings.** ``print(Hello)`` treats ``Hello`` as
   a variable name and raises ``NameError`` if that name is undefined.
   ``print("Hello")`` prints the string.
2. **Using assignment instead of comparison.** ``=`` assigns a value, while
   ``==`` compares values. Write ``if x == 5:`` to test whether ``x`` equals
   five; ``if x = 5:`` is invalid syntax.
3. **Using an invalid list index.** Indexes start at zero, so a list with
   three items has indexes ``0`` through ``2``; accessing ``items[3]`` raises
   ``IndexError``. See :ref:`Lists <python-lists>`.
4. **Trying to change a string in place.** Strings are immutable, so
   ``name[0] = "P"`` raises ``TypeError``. Create a new string instead, for
   example ``name = "P" + name[1:]``. See
   :ref:`Mutable and Immutable Objects <python-mutability>`.
5. **Using a mutable default argument.** A default such as ``items=[]`` is
   created once when the function is defined, so changes can leak between
   calls. Use ``None`` as a sentinel and create a fresh list inside:

   .. code-block:: python

      def add_item(item, items=None):
          if items is None:
              items = []
          items.append(item)
          return items

      print(add_item("a"))  # ["a"]
      print(add_item("b"))  # ["b"]

Counting with ``collections.Counter``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``collections.Counter`` is a dictionary subclass for counting hashable
elements. It accepts an iterable such as a list, tuple, or string, or an
existing mapping of elements to counts. Use it for word frequencies, event
tallies, or inventory comparisons:

.. code-block:: python

   from collections import Counter

   values = [1, 2, 2, 3, 1, 2]
   counts = Counter(values)

   print(counts[2])                # 3
   print(counts["missing"])        # 0; a missing key has a zero count
   print(counts.most_common(2))    # [(2, 3), (1, 2)]

``Counter("hello")`` counts characters. A set can also be passed, but a set
removes duplicates before ``Counter`` receives it, so use a list or another
sequence when repeated values matter. Elements must be hashable, just like
dictionary keys.

Useful methods include:

* ``most_common(n)`` returns the ``n`` most frequent ``(element, count)``
  pairs. Ties follow the order elements first appeared in the input.
* ``update(iterable)`` adds counts to the existing counter; it does not replace
  them.
* ``subtract(iterable)`` subtracts counts and can leave zero or negative
  values. By contrast, the ``-`` operator omits non-positive results.
* ``elements()`` repeats each element according to its positive count.
* ``keys()`` and ``values()`` provide dictionary-style views of the distinct
  elements and their counts. ``len(counts)`` is the number of distinct keys.
* ``total()`` sums the counts (available in Python 3.10 and later).

Counter arithmetic treats counts like a multiset:

.. code-block:: python

   available = Counter(apples=2, pears=1)
   requested = Counter(apples=1, pears=2)

   print(available + requested)  # Add counts
   print(available - requested)  # Keep positive differences
   print(available & requested)  # Minimum count for each key
   print(available | requested)  # Maximum count for each key

Use ordinary dictionaries for arbitrary numeric values or domain data that
does not represent counts. For the complete API, see the `Python standard
library reference for Counter
<https://docs.python.org/3/library/collections.html#collections.Counter>`__.

.. _python-assignment-equality-identity:

Assignment, Equality, and Identity
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``=`` binds a name to an object. ``==`` compares values, while ``is`` compares
object identity.

.. code-block:: python

   first = [1, 2]
   second = [1, 2]
   alias = first

   assert first == second
   assert first is not second
   assert alias is first

.. figure:: assets/python-object-identity.svg
   :alt: first and alias both reference the same list object. second references a distinct list with
         equal values. first == second is true, first is second is false, and alias is first is
         true. Mutating the shared object is visible through both first and alias.
   :align: center
   :width: 100%
   :class: topic-infographic

   Assignment binds names to objects; it does not copy the object.

Use ``is None`` and ``is not None`` for ``None`` checks. Do not use ``is`` to
compare strings, numbers, or other values merely because a small example seems
to work; interpreter caching is an implementation detail.

.. _python-sequence-slicing:

Slicing
^^^^^^^

The form ``sequence[start:stop:step]`` includes ``start`` and excludes
``stop``. Omitted bounds use the beginning or end of the sequence.

.. code-block:: python

   values = [0, 1, 2, 3, 4]

   assert values[1:4] == [1, 2, 3]
   assert values[:2] == [0, 1]
   assert values[::2] == [0, 2, 4]
   assert values[::-1] == [4, 3, 2, 1, 0]

.. _python-palindrome-check:

Palindrome Checking
^^^^^^^^^^^^^^^^^^^

A classic, idiomatic application of negative step slicing (``[::-1]``) is
verifying whether a sequence is a **palindrome** (reads identically forward
and backward):

.. code-block:: python

   def is_palindrome(text: str) -> bool:
       """Check whether a string reads identically forward and backward."""
       return text == text[::-1]

   assert is_palindrome("racecar") is True
   assert is_palindrome("radar") is True
   assert is_palindrome("python") is False
   assert is_palindrome("") is True  # An empty string is symmetric

Understanding the Slicing Mechanism
"""""""""""""""""""""""""""""""""""

When executing ``text[::-1]``:

1. Python allocates a new string in memory containing the characters in reverse
   order by stepping backward from the last element to the first.
2. The comparison ``text == text[::-1]`` checks value equality across both
   strings in :math:`O(n)` time.
3. This creates a temporary reversed string in memory, requiring :math:`O(n)` space.
   Because Python string slicing executes directly in optimized C loops within
   CPython, this is fast and expressive for typical in-memory strings.

Handling Real-World Phrases (Ignoring Punctuation and Case)
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

Real-world strings often contain mixed casing, spaces, or punctuation (such as
*"A man, a plan, a canal: Panama"*). To verify such phrases, normalize the
string first by filtering alphanumeric characters and converting to lowercase:

.. code-block:: python

   def is_palindrome_phrase(text: str) -> bool:
       """Verify palindrome property ignoring casing, spaces, and punctuation."""
       cleaned = "".join(char.lower() for char in text if char.isalnum())
       return cleaned == cleaned[::-1]

   assert is_palindrome_phrase("A man, a plan, a canal: Panama") is True
   assert is_palindrome_phrase("Was it a car or a cat I saw?") is True
   assert is_palindrome_phrase("No lemon, no melon") is True
   assert is_palindrome_phrase("Not a palindrome") is False

Slicing vs. In-Place Two Pointers
"""""""""""""""""""""""""""""""""

When working with very long text, large data streams, or memory-constrained
environments, allocating a complete reversed copy of the string in memory can
be inefficient. The alternative is the **Two Pointers** algorithm:

- Pointers start at opposite ends (index ``0`` and ``len - 1``) and move inward.
- Characters are compared pair by pair, terminating early on the first mismatch.
- Achieves :math:`O(n)` time complexity while using strictly :math:`O(1)` auxiliary
  space.

For the algorithmic implementation of this pattern, see
:ref:`Two Pointers in DSA Patterns <dsa-two-pointers>`.

.. _python-armstrong-number:

Armstrong Number (Narcissistic Number) Verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An **Armstrong number** (also termed a **narcissistic number**, **pluperfect
digital invariant**, or **plus-perfect number**) of :math:`k` digits is a
non-negative integer equal to the sum of each of its digits raised to the power
of :math:`k`:

.. math::

   N = \sum_{i=1}^{k} d_i^k \quad \text{where } d_i \text{ is the } i\text{-th digit and } k = \lfloor \log_{10} N \rfloor + 1

Examples across different digit lengths:

- **1-digit numbers** (:math:`0` to :math:`9`): All are trivially Armstrong numbers (:math:`7^1 = 7`, :math:`0^1 = 0`).
- **3-digit numbers**: :math:`153 = 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153`, :math:`370 = 3^3 + 7^3 + 0^3 = 27 + 343 + 0 = 370`, :math:`371`, and :math:`407`.
- **4-digit numbers**: :math:`1634 = 1^4 + 6^4 + 3^4 + 4^4 = 1 + 1296 + 81 + 256 = 1634`, :math:`8208`, and :math:`9474`.

Negative numbers are not Armstrong numbers.

Idiomatic Pythonic Implementation
"""""""""""""""""""""""""""""""""

The most readable and idiomatic implementation in Python converts the integer to
a string. This provides instant access to the digit count (:math:`k = \text{len(digits)}`)
and allows summing digit powers cleanly using a generator expression:

.. code-block:: python

   def is_armstrong(number: int) -> bool:
       """Check whether a non-negative integer is an Armstrong (narcissistic) number."""
       if number < 0:
           return False
       digits = str(number)
       num_digits = len(digits)
       total = sum(int(digit) ** num_digits for digit in digits)
       return total == number

   # Unit assertions across various digit widths
   assert is_armstrong(0) is True
   assert is_armstrong(7) is True
   assert is_armstrong(153) is True
   assert is_armstrong(370) is True
   assert is_armstrong(371) is True
   assert is_armstrong(407) is True
   assert is_armstrong(1634) is True
   assert is_armstrong(8208) is True
   assert is_armstrong(9474) is True
   assert is_armstrong(10) is False
   assert is_armstrong(100) is False
   assert is_armstrong(-153) is False

Interactive Command-Line Execution
""""""""""""""""""""""""""""""""""

For standalone scripts and interactive practice, read an integer from standard
input and report the verification result:

.. code-block:: python

   def is_armstrong(number: int) -> bool:
       if number < 0:
           return False
       digits = str(number)
       num_digits = len(digits)
       total = sum(int(digit) ** num_digits for digit in digits)
       return total == number

   if __name__ == "__main__":
       num = int(input("Enter a number: "))
       if is_armstrong(num):
           print(f"{num} is an Armstrong number.")
       else:
           print(f"{num} is not an Armstrong number.")

Pure Mathematical Digit Extraction (O(1) Space)
"""""""""""""""""""""""""""""""""""""""""""""""

In memory-constrained environments or to avoid allocating temporary string
objects, count and extract digits arithmetically using modulo (``% 10``) and
integer division (``// 10``):

.. code-block:: python

   def is_armstrong_math(number: int) -> bool:
       """Verify Armstrong property mathematically without string allocation."""
       if number < 0:
           return False
       if number == 0:
           return True

       # Count total digits k
       temp = number
       num_digits = 0
       while temp > 0:
           num_digits += 1
           temp //= 10

       # Accumulate each digit raised to power k
       temp = number
       total = 0
       while temp > 0:
           digit = temp % 10
           total += digit ** num_digits
           temp //= 10

       return total == number

   assert is_armstrong_math(153) is True
   assert is_armstrong_math(9474) is True
   assert is_armstrong_math(123) is False

Finding Armstrong Numbers in a Range
""""""""""""""""""""""""""""""""""""

Use a list comprehension to filter all Armstrong numbers within a given numerical
range:

.. code-block:: python

   def find_armstrong_numbers(start: int, stop: int) -> list[int]:
       """Return all Armstrong numbers within the interval [start, stop)."""
       return [num for num in range(max(0, start), stop) if is_armstrong(num)]

   assert find_armstrong_numbers(1, 1000) == [
       1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407
   ]

Complexity and Trade-offs
"""""""""""""""""""""""""

- **Time Complexity**: :math:`O(d)` where :math:`d = \lfloor \log_{10} N \rfloor + 1` is the number of digits. Each digit is processed twice (once to count, once to exponentiate and sum).
- **Space Complexity**:
  - String conversion: :math:`O(d)` auxiliary space to store the string representation.
  - Mathematical modulo: :math:`O(1)` auxiliary space using only scalar integer variables.

.. _python-prime-numbers:

Prime Number Verification and Generation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A **prime number** is a natural number strictly greater than :math:`1` that has
no positive integer divisors other than :math:`1` and itself. The sequence of
prime numbers begins:

.. math::

   2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, \dots

Core properties:

- :math:`0` and :math:`1` are not prime numbers.
- Negative integers are not prime numbers.
- :math:`2` is the smallest and only even prime number; all other even integers are composite.
- Any non-prime integer :math:`n > 1` has at least one prime factor :math:`p \le \sqrt{n}`.

Baseline Trial Division (O(n))
""""""""""""""""""""""""""""""

The baseline trial division approach checks whether any integer between :math:`2`
and :math:`x - 1` divides :math:`x` without a remainder:

.. code-block:: python

   def is_prime_naive(x: int) -> bool:
       """Test primality by checking all integers up to x - 1."""
       if x < 2:
           return False
       elif x == 2:
           return True
       for n in range(2, x):
           if x % n == 0:
               return False
       return True

   assert is_prime_naive(2) is True
   assert is_prime_naive(13) is True
   assert is_prime_naive(15) is False

While intuitive, this algorithm performs up to :math:`O(n)` division operations,
making it slow for large numbers.

Optimized Trial Division (O(sqrt(n)))
"""""""""""""""""""""""""""""""""""""

If :math:`n` is composite, it can be factored into :math:`n = a \times b`. If both
factors were strictly greater than :math:`\sqrt{n}`, their product would exceed
:math:`n`, which is impossible. Thus, at least one factor must satisfy
:math:`a \le \sqrt{n}`.

Furthermore, after checking :math:`2` and :math:`3`, all subsequent primes follow
the form :math:`6k \pm 1` (:math:`5, 7, 11, 13, 17, 19, \dots`), allowing us to
skip multiples of :math:`2` and :math:`3`:

.. code-block:: python

   def is_prime(x: int) -> bool:
       """Check primality using optimized O(sqrt(n)) trial division."""
       if x < 2:
           return False
       if x in (2, 3):
           return True
       if x % 2 == 0 or x % 3 == 0:
           return False

       divisor = 5
       while divisor * divisor <= x:
           if x % divisor == 0 or x % (divisor + 2) == 0:
               return False
           divisor += 6
       return True

   assert is_prime(29) is True
   assert is_prime(49) is False  # 7 * 7
   assert is_prime(1) is False
   assert is_prime(0) is False

Generating Prime Numbers in a Range: List Accumulation
""""""""""""""""""""""""""""""""""""""""""""""""""""""

Iterate through the half-open range :math:`[a, b)` and filter primes into an
accumulator list:

.. code-block:: python

   def prime_generator(a: int, b: int) -> list[int]:
       """Return a list of all prime numbers in the range [a, b)."""
       prime_numbers = []
       for i in range(a, b):
           if is_prime(i):
               prime_numbers.append(i)
       return prime_numbers

   # Interactive range execution
   if __name__ == "__main__":
       # Example: collect primes between 10 and 30
       start_val = 10
       end_val = 30
       print(list(prime_generator(start_val, end_val)))
       # Output: [11, 13, 17, 19, 23, 29]

Memory-Efficient Streaming Generator with ``yield``
"""""""""""""""""""""""""""""""""""""""""""""""""""

When scanning broad numerical ranges, materializing all primes into a single list
can consume excessive memory. A generator function using ``yield`` computes primes
lazily on demand:

.. code-block:: python

   from typing import Iterator

   def stream_primes(start: int, stop: int) -> Iterator[int]:
       """Yield primes in [start, stop) lazily without storing the entire sequence."""
       for number in range(max(2, start), stop):
           if is_prime(number):
               yield number

   # Stream only the first 5 primes >= 100
   first_five = [prime for _, prime in zip(range(5), stream_primes(100, 1000))]
   assert first_five == [101, 103, 107, 109, 113]

Bulk Prime Generation: Sieve of Eratosthenes
""""""""""""""""""""""""""""""""""""""""""""

When generating all primes up to a fixed limit :math:`N`, individual trial
division takes :math:`O(N \sqrt{N})` time. The **Sieve of Eratosthenes** computes
all primes up to :math:`N` simultaneously in :math:`O(N \log \log N)` time by
crossing off composite multiples in a Boolean array:

.. code-block:: python

   def sieve_of_eratosthenes(limit: int) -> list[int]:
       """Compute all primes <= limit using the Sieve of Eratosthenes."""
       if limit < 2:
           return []

       is_prime_table = [True] * (limit + 1)
       is_prime_table[0] = is_prime_table[1] = False

       for factor in range(2, int(limit**0.5) + 1):
           if is_prime_table[factor]:
               # Mark multiples of factor starting from factor^2
               for multiple in range(factor * factor, limit + 1, factor):
                   is_prime_table[multiple] = False

       return [num for num, prime in enumerate(is_prime_table) if prime]

   assert sieve_of_eratosthenes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

Primality and Generation Complexity Comparison
""""""""""""""""""""""""""""""""""""""""""""""

.. list-table:: Primality and prime generation trade-offs
   :header-rows: 1
   :widths: 25 25 25 25
   :class: wrapped-table

   * - Method
     - Time Complexity
     - Space Complexity
     - Recommended Use Case
   * - **Naive Trial Division**
     - :math:`O(n)` per test
     - :math:`O(1)`
     - Small values (:math:`n < 50`), introductory demonstrations.
   * - **Optimized Trial Division**
     - :math:`O(\sqrt{n})` per test
     - :math:`O(1)`
     - Verifying individual large candidate numbers (e.g., cryptographic keys).
   * - **Sieve of Eratosthenes**
     - :math:`O(n \log \log n)` total
     - :math:`O(n)`
     - Generating all primes up to a fixed bound :math:`N` (e.g., :math:`N \le 10^7`).

For algorithmic details and the C++ implementation of the sieve pattern, see
:ref:`dsa-prime-sieve`.

.. _python-factorial:

Factorial Calculation
^^^^^^^^^^^^^^^^^^^^^

The **factorial** of a non-negative integer :math:`n` (written :math:`n!`) is the
product of all positive integers less than or equal to :math:`n`:

.. math::

   n! = \prod_{i=1}^{n} i = n \times (n - 1) \times (n - 2) \times \dots \times 1

Key properties:

- :math:`0! = 1` by mathematical definition (the empty product).
- :math:`1! = 1`.
- Factorial is undefined for negative integers.
- Growth rate is super-exponential: :math:`5! = 120`, :math:`10! = 3{,}628{,}800`, :math:`20! \approx 2.43 \times 10^{18}`.

Recursive Implementation
""""""""""""""""""""""""

A recursive function computes factorial by expressing :math:`n!` in terms of
:math:`(n - 1)!`:

.. code-block:: python

   def factorial(x: int) -> int:
       """Calculate factorial recursively."""
       if x < 0:
           raise ValueError("Factorial is undefined for negative integers.")
       if x <= 1:
           return 1
       return x * factorial(x - 1)

   print(factorial(5))  # Output: 120
   assert factorial(0) == 1
   assert factorial(1) == 1
   assert factorial(5) == 120

Recursive Execution Model and Depth Limits
""""""""""""""""""""""""""""""""""""""""""

Each recursive invocation allocates a new activation frame on Python's call
stack. When evaluating ``factorial(5)``:

.. code-block:: text

   factorial(5)
     ↳ 5 * factorial(4)
             ↳ 4 * factorial(3)
                     ↳ 3 * factorial(2)
                             ↳ 2 * factorial(1)
                                     ↳ returns 1
                             ↳ 2 * 1 = 2
                     ↳ 3 * 2 = 6
             ↳ 4 * 6 = 24
     ↳ 5 * 24 = 120

Python enforces a maximum recursion depth limit (typically 1,000 frames) to
prevent stack overflow. Evaluating ``factorial(1500)`` recursively raises:

.. code-block:: text

   RecursionError: maximum recursion depth exceeded in comparison

For activation records, stack push/pop dynamics, and tail recursion analysis, see
:ref:`dsa-recursion`.

Iterative Implementation (O(1) Auxiliary Space)
"""""""""""""""""""""""""""""""""""""""""""""""

To avoid call stack overhead and compute factorials safely for large :math:`n`,
use an iterative ``for`` loop with an accumulator:

.. code-block:: python

   def factorial_iterative(x: int) -> int:
       """Calculate factorial iteratively using O(1) auxiliary memory."""
       if x < 0:
           raise ValueError("Factorial is undefined for negative integers.")
       result = 1
       for i in range(2, x + 1):
           result *= i
       return result

   assert factorial_iterative(5) == 120
   assert factorial_iterative(10) == 3628800

Built-in Standard Library: math.factorial
"""""""""""""""""""""""""""""""""""""""""

For production workflows, use Python's built-in ``math.factorial()``. It is
implemented directly in C, performs fast arbitrary-precision integer arithmetic,
and validates non-negative inputs:

.. code-block:: python

   import math

   assert math.factorial(5) == 120
   assert math.factorial(0) == 1
   assert math.factorial(20) == 2432902008176640000

Method Comparison
"""""""""""""""""

.. list-table:: Factorial implementation trade-offs
   :header-rows: 1
   :widths: 22 26 26 26
   :class: wrapped-table

   * - Method
     - Time Complexity
     - Space Complexity
     - Notes
   * - **Recursive**
     - :math:`O(n)`
     - :math:`O(n)` stack frames
     - Expressive and mathematically direct; constrained by call stack limit (:math:`n < 1000`).
   * - **Iterative**
     - :math:`O(n)`
     - :math:`O(1)` memory
     - Safe for large :math:`n`; no recursion depth limit.
   * - **math.factorial**
     - :math:`O(n)`
     - :math:`O(1)` auxiliary memory
     - Fastest in CPython; optimized C implementation handling arbitrary-precision integers.

Ranges
^^^^^^

``range()`` represents an immutable sequence of integers without building a
list of all of them. ``range(stop)`` starts at zero. The three-argument form
``range(start, stop, step)`` starts at ``start`` and advances by ``step``. In
both forms, the ``stop`` value is excluded. The step defaults to ``1`` and
cannot be zero.

.. code-block:: python

   list(range(5))         # [0, 1, 2, 3, 4]
   list(range(1, 5))      # [1, 2, 3, 4]
   list(range(2, 10, 2))  # [2, 4, 6, 8]

Use a range directly in a loop; convert it to a list only when you need a
list value:

.. code-block:: python

   for number in range(5):
       print(number)

Membership and Logic
^^^^^^^^^^^^^^^^^^^^

``in`` and ``not in`` test whether an item is present in a collection. For a
dictionary, membership tests its keys. ``==`` checks value equality, while
``is`` checks whether two names refer to the same object; use ``is None`` for
``None`` checks. See :ref:`Assignment, Equality, and Identity
<python-assignment-equality-identity>` for examples.

``not`` negates a truth value and returns a Boolean. ``and`` requires both
operands to be truthy; ``or`` requires at least one. These operators
short-circuit, and ``and`` or ``or`` can return an operand rather than a
literal ``True`` or ``False``.

.. code-block:: python

   numbers = [1, 2, 3]
   print(2 in numbers)                 # True
   print(4 not in numbers)             # True
   print("apple" in {"apple": 3})      # True; dictionary key membership
   print(2 in numbers and 3 == 3)       # True
   print(not (4 in numbers))           # True

Iterables, Iterators, and Generators
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An iterable can create an iterator. An iterator returns one value at a time
through ``__next__()`` and raises ``StopIteration`` when exhausted. A generator
is an iterator produced by a function containing ``yield`` or by a generator
expression.

.. code-block:: python

   def countdown(start: int):
       while start > 0:
           yield start
           start -= 1

   numbers = countdown(3)
   assert iter(numbers) is numbers
   assert next(numbers) == 3

Generators evaluate lazily, which is useful for streams and large inputs, but
they are normally consumed only once.

Small Functions and Lambdas
^^^^^^^^^^^^^^^^^^^^^^^^^^^

A ``lambda`` expression creates a small anonymous function using the form
``lambda parameters: expression``. It can accept zero or more arguments, but
its body must be one expression; that expression's value is returned
implicitly. Lambdas are useful for short inline callbacks. Prefer ``def`` for
reusable named functions, or when the function needs multiple statements,
annotations, or a docstring.

.. code-block:: python

   add = lambda x, y: x + y
   print(add(5, 3))  # 8

   numbers = [1, 2, 3, 4, 5]
   squares = list(map(lambda number: number ** 2, numbers))
   evens = list(filter(lambda number: number % 2 == 0, numbers))
   print(squares)  # [1, 4, 9, 16, 25]
   print(evens)    # [2, 4]

   students = [("Vishal", 23), ("Amit", 21), ("Neha", 25)]
   by_age = sorted(students, key=lambda student: student[1])
   print(by_age)   # [('Amit', 21), ('Vishal', 23), ('Neha', 25)]

``map()`` and ``filter()`` return iterators in Python 3; wrap them in
``list()`` when you need to materialize the results. For common transformations
and filters, comprehensions are often easier to read:

.. code-block:: python

   squares = [number ** 2 for number in numbers]
   evens = [number for number in numbers if number % 2 == 0]

``sorted()`` returns a new list, while ``list.sort()`` changes the original
list in place. Both accept a ``key`` function, often a short lambda.

Object-Oriented Terms
^^^^^^^^^^^^^^^^^^^^^

- **Encapsulation** keeps related state and behavior behind a clear interface.
  A leading underscore marks a non-public name by convention; it is not a
  security boundary.
- **Inheritance** lets a subclass reuse or specialize behavior from a base
  class. Prefer composition when the relationship is not truly "is a".
- **Polymorphism** allows different objects to support the same operation.
  Python often uses duck typing: callers depend on supported behavior rather
  than a specific class hierarchy.
- **Dynamic typing** means a name is not restricted to one declared runtime
  type. Type hints improve tooling and review but are not enforced by the
  interpreter by default.

Packages, Style, and Memory
^^^^^^^^^^^^^^^^^^^^^^^^^^^

- ``python -m pip install PACKAGE_NAME`` installs a package into the active
  interpreter environment. Prefer a virtual environment and record project
  dependencies.
- PEP 8 is the standard Python style guide. Automated formatters and linters
  can enforce a consistent project policy.
- Python manages object lifetime automatically. CPython primarily uses
  reference counting and also detects reference cycles; other Python
  implementations may use different garbage-collection strategies.
- CPython commonly compiles source to bytecode executed by its virtual
  machine. Performance differences from languages such as C depend on the
  implementation, workload, libraries, and runtime behavior, not a simple
  "compiled versus interpreted" label.

---

.. _python-modules-and-packages:

Modules and Packages
--------------------

A **module** is a Python file (ending in ``.py``) containing executable code,
function definitions, classes, and variables. A **package** is a directory that
contains multiple modules and a special ``__init__.py`` file, organizing related
modules into a cohesive dotted namespace.

Key Benefits
~~~~~~~~~~~~

* **Code Reusability**: Write functions, classes, or logic once and reuse them
  across multiple programs without duplicate code.
* **Maintainability & Clean Structure**: Break large programs into small,
  focused files that each handle a single responsibility.
* **Namespace Isolation**: Avoid variable and function name collisions across
  different parts of a system.
* **Standard Library Access**: Leverage Python's rich ecosystem of built-in
  modules ("batteries included") immediately.

Using Built-in Modules
~~~~~~~~~~~~~~~~~~~~~~

Python includes an extensive standard library. Built-in modules are available
without installing third-party packages.

Working with the ``math`` Module
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Import the entire module to access mathematical functions via dot notation, or
import specific functions directly:

.. code-block:: python

   # Import the whole module
   import math

   print(math.sqrt(25))  # Output: 5.0
   print(math.pi)        # Output: 3.141592653589793

   # Import specific functions into the current namespace
   from math import sqrt, pi

   print(sqrt(36))       # Output: 6.0
   print(pi)             # Output: 3.141592653589793

Working with the ``random`` Module
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Generate pseudo-random numbers or make selections from sequences using ``random``:

.. code-block:: python

   import random

   # Generate a random integer between 1 and 10 (inclusive)
   lucky_number = random.randint(1, 10)
   print("Random number:", lucky_number)

   # Randomly choose an item from a list or sequence
   selected_item = random.choice(["A", "B", "C"])
   print("Random choice:", selected_item)

Other common standard-library modules include ``os`` (operating system interfaces),
``sys`` (interpreter variables and paths), ``json`` (serialization), ``datetime``
(date/time parsing), and ``pathlib`` (object-oriented filesystem paths).

Importing Syntax Variations and Aliases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Python provides several ways to import modules and individual definitions:

1. **Import the Whole Module**:

   .. code-block:: python

      import math

      result = math.sqrt(49)

2. **Import Specific Definitions**:

   .. code-block:: python

      from math import sqrt

      result = sqrt(49)

3. **Using Aliases with ``as``**:
   Rename modules or functions to prevent naming conflicts or shorten long names:

   .. code-block:: python

      # Module alias
      import math as m

      print(m.sqrt(64))  # Output: 8.0

      # Function alias
      from math import sqrt as calculate_square_root

      print(calculate_square_root(81))  # Output: 9.0

4. **Avoid Wildcard Imports**:

   .. code-block:: python

      # DANGEROUS: Avoid in production and large projects
      from math import *

   Wildcard imports (``from module import *``) clutter the local namespace,
   obscure where names originate, disable static analysis, and can silently
   overwrite existing variables or functions.

Creating and Importing a Custom Module
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Any Python file can function as an importable module. The file name becomes the
module name.

Step 1: Define the Module (``mymodule.py``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   # mymodule.py

   def greet(name: str) -> str:
       """Return a personalized greeting message."""
       return f"Hello {name}!"

   VERSION = "1.0.0"

Step 2: Import into a Main Program (``main.py``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Place ``main.py`` in the same directory as ``mymodule.py`` (or in a location on
Python's ``sys.path``) and import it:

.. code-block:: python

   # main.py
   import mymodule

   print(mymodule.greet("Python"))  # Output: Hello Python!
   print(mymodule.VERSION)          # Output: 1.0.0

You can also import specific functions or use aliases:

.. code-block:: python

   from mymodule import greet as welcome

   print(welcome("Anil"))  # Output: Hello Anil!

Creating and Organizing Packages
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **package** is a collection of modules stored in a folder structure.
Directories containing an ``__init__.py`` file are treated by Python as regular
packages.

Minimal Package Structure
^^^^^^^^^^^^^^^^^^^^^^^^^

A basic package can be structured as follows:

.. code-block:: text

   my_package/
   ├── __init__.py
   └── module1.py

In ``my_package/module1.py``:

.. code-block:: python

   def greet() -> str:
       return "Greetings from module1 inside my_package!"

Importing from the package in your application:

.. code-block:: python

   # Import module from package
   from my_package import module1

   print(module1.greet())

   # Import with alias
   from my_package import module1 as m1

   print(m1.greet())

Application Package Layout
^^^^^^^^^^^^^^^^^^^^^^^^^^

As projects scale, organize features into structured subpackages:

.. code-block:: text

   shop_project/
   ├── pyproject.toml
   ├── shop_app/
   │   ├── __init__.py
   │   ├── main.py
   │   ├── models.py
   │   ├── services.py
   │   └── utils.py
   └── tests/
       └── test_services.py

Use absolute imports when referencing modules across an application:

.. code-block:: python

   from shop_app.models import Product
   from shop_app.services import calculate_total

Within a package, explicit relative imports can express internal relationships:

.. code-block:: python

   from .models import Product

Prefer one import style consistently. Application entry points intended to run
as standalone scripts should always use absolute imports.

The Role of ``__init__.py``
^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Package Marker**: Informs Python that the directory should be treated as a
  package.
* **Initialization**: Code inside ``__init__.py`` executes automatically when the
  package is first imported.
* **Public API Definition**: Use the ``__all__`` list in ``__init__.py`` to
  explicitly declare which modules, classes, or functions are exported.

.. legacy-anchor:: how-imports-work

Python Import Mechanism
~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: assets/python-topic-map.svg
   :alt: An import request first checks sys.modules. A cached module is reused. Otherwise finders
         locate a module specification, typically using sys.path or a package path, and a loader
         initializes the module. The module enters the cache and the requested name is bound in the
         caller; errors interrupt the path.
   :align: center
   :width: 100%
   :class: topic-infographic

   Python reuses loaded modules before asking finders and loaders.

At a high level, an import:

1. Checks ``sys.modules`` for an already loaded module.
2. Uses Python's import machinery to find the requested module.
3. Creates and initializes the module when it is not already loaded.
4. Binds the imported module or selected names in the current namespace.

For ordinary filesystem imports, Python searches locations from ``sys.path``.
Those locations are initialized from the script directory or current
directory, ``PYTHONPATH``, and installation defaults such as
``site-packages``.

Module-level code normally runs only on the first import in an interpreter
session because loaded modules are cached in ``sys.modules``. Python may also
store compiled bytecode in ``__pycache__`` to speed up later loading; this is a
different cache.

Inspect the active search path when diagnosing an import problem:

.. code-block:: python

   import sys

   for location in sys.path:
       print(location)

Do not routinely patch ``sys.path`` inside application code. Install the
project in its virtual environment or run it from the correct project root.

Run and Verify a Package
~~~~~~~~~~~~~~~~~~~~~~~~

From the directory that contains ``shop_app``, run its entry module with:

.. code-block:: bash

   python -m shop_app.main

Verify which file Python imported:

.. code-block:: bash

   python -c "import shop_app; print(shop_app.__file__)"

Troubleshooting Imports
~~~~~~~~~~~~~~~~~~~~~~~

``ModuleNotFoundError``
   Confirm the virtual environment is active, the dependency is installed,
   and the command runs from the expected project root.

``ImportError: attempted relative import with no known parent package``
   Run the entry point as a module, such as ``python -m shop_app.main``,
   instead of running a package file directly.

Unexpected module is imported
   Check ``module.__file__``. A local file named after a standard-library or
   third-party module, such as ``json.py`` or ``requests.py``, can shadow the
   intended module.

Circular import
   Move shared definitions into a lower-level module, import at a clearer
   boundary, or redesign the dependency direction. Delaying an import inside a
   function can sometimes unblock a cycle, but it should not hide a confused
   architecture.

Module and Package Best Practices
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Guideline
     - Rationale
   * - **One responsibility per module**
     - Keeps files short, focused, and easy to test or debug independently.
   * - **Group related modules into packages**
     - Use directories with ``__init__.py`` to establish a clean hierarchical namespace as projects grow.
   * - **Explicit imports over wildcards**
     - Avoid ``from module import *``. Always name imports explicitly or import the module namespace.
   * - **Use aliases intentionally**
     - Apply ``as`` to prevent naming collisions or shorten established library namespaces.
   * - **Never shadow standard library names**
     - Do not name project files ``math.py``, ``random.py``, ``test.py``, or ``json.py``, which breaks built-in imports.
   * - **Inspect with built-in tools**
     - In the interactive REPL, use ``help(module)`` and ``dir(module)`` to explore available functions, classes, and docstrings.

References
~~~~~~~~~~

- `Python tutorial: Modules
  <https://docs.python.org/3/tutorial/modules.html>`__
- `Python language reference: The import system
  <https://docs.python.org/3/reference/import.html>`__

Related Topics
--------------

- :doc:`Programming Language Domains and Ecosystems <programming_language_domains>`:
  Explore Python's ecosystem across artificial intelligence, machine learning,
  data analytics, web frameworks (Django/FastAPI), automation, game development,
  and hardware/IoT alongside JavaScript and Swift.
- :doc:`Python for Data Analysis <../data_analytics/python_for_data_analysis>`:
  Hands-on data wrangling with Pandas, NumPy, and statistical modeling.
- :doc:`Swift <swift>`:
  Compiled systems and application language featuring ARC memory determinism.
- :doc:`Go for DevOps Tools <go>`:
  Compiled command-line utilities and cloud-native services.

Language References
-------------------

- `Python data model <https://docs.python.org/3/reference/datamodel.html>`__
- `Python tutorial: Data Structures <https://docs.python.org/3/tutorial/datastructures.html>`__
- `Built-in functions <https://docs.python.org/3/library/functions.html>`__
- `collections.Counter <https://docs.python.org/3/library/collections.html#collections.Counter>`__
- `PEP 8 style guide <https://peps.python.org/pep-0008/>`__
