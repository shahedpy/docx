Python
======

This page collects practical Python language and project-organization notes.

Small Language Examples
-----------------------

Python Developer Learning Path
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use this order when building Python skill from fundamentals toward practical
application work:

1. Set up Python, a virtual environment, ``pip``, and an editor.
2. Learn variables, built-in data types, operators, input, and output.
3. Practice conditionals, loops, boolean logic, and small command-line
   programs.
4. Work with lists, tuples, sets, dictionaries, strings, slicing, and
   comprehensions.
5. Write functions with clear parameters, return values, and small testable
   responsibilities.
6. Learn classes, objects, inheritance, encapsulation, and common special
   methods.
7. Read and write ``.txt``, ``.csv``, and ``.json`` files with context
   managers.
8. Handle exceptions deliberately and add logging where failures need to be
   diagnosed later.
9. Use Git, branches, pull requests, and readable ``README`` files for project
   collaboration.
10. Build a small API, automation script, scraper, or dashboard, then add tests
    and deployment notes.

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

Swap Values without a Temporary Variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   a = 10
   b = 20

   a, b = b, a

Python Language Quick Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Type Conversion (Casting)
^^^^^^^^^^^^^^^^^^^^^^^^^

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
arithmetic. This string literal stands in for a user's response:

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

.. _python-lists:

Lists
^^^^^

A list is an ordered, mutable sequence that holds zero or more items. Create
one with square brackets; lists can contain mixed types or nested lists, though
keeping related items in a consistent shape usually makes code easier to use:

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

These errors are easy to make while learning Python. Some have dedicated
explanations above; use the links to review the full examples.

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

How Imports Work
~~~~~~~~~~~~~~~~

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

Language References
-------------------

- `Python data model <https://docs.python.org/3/reference/datamodel.html>`__
- `Python tutorial: Data Structures <https://docs.python.org/3/tutorial/datastructures.html>`__
- `Built-in functions <https://docs.python.org/3/library/functions.html>`__
- `collections.Counter <https://docs.python.org/3/library/collections.html#collections.Counter>`__
- `PEP 8 style guide <https://peps.python.org/pep-0008/>`__
