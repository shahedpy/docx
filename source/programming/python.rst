Python
======

This page collects practical Python language and project-organization notes.

Modules and Packages
--------------------

A **module** is a Python file that contains reusable definitions and
statements. A **package** organizes related modules under a dotted namespace.
Regular packages normally contain an ``__init__.py`` file; namespace packages
are an advanced exception and may span multiple directories without one.

Use modules and packages to:

- Reuse functions and classes without copying code.
- Keep related responsibilities together.
- Make code easier to test, review, and maintain.
- Give larger applications clear import and ownership boundaries.

Create and Import a Module
~~~~~~~~~~~~~~~~~~~~~~~~~~

Create ``calculator.py``:

.. code-block:: python

   def add(left: int, right: int) -> int:
       return left + right

Import the module from another file in the same directory:

.. code-block:: python

   import calculator

   total = calculator.add(2, 3)
   print(total)

Import a specific name when the shorter form remains clear:

.. code-block:: python

   from calculator import add

   print(add(2, 3))

Avoid ``from calculator import *``. Wildcard imports hide where names came
from and can overwrite existing names.

Package Structure
~~~~~~~~~~~~~~~~~

A small application can group related modules like this:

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

Use an absolute import when the full package path makes the dependency clear:

.. code-block:: python

   from shop_app.models import Product
   from shop_app.services import calculate_total

Within a package, an explicit relative import can express a local relationship:

.. code-block:: python

   from .models import Product

Prefer one import style consistently. Application entry points intended to run
as scripts should use absolute imports.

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

References
~~~~~~~~~~

- `Python tutorial: Modules
  <https://docs.python.org/3/tutorial/modules.html>`__
- `Python language reference: The import system
  <https://docs.python.org/3/reference/import.html>`__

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

Python Language Quick Reference
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mutable and Immutable Objects
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Mutable objects can change in place. Lists, dictionaries, sets, and most class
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

A ``lambda`` creates a single-expression anonymous function. Use it for short
callbacks; use ``def`` when the behavior needs a name, annotations,
documentation, or multiple statements.

.. code-block:: python

   products = [
       {"name": "Mouse", "price": 25},
       {"name": "Keyboard", "price": 50},
   ]

   products.sort(key=lambda product: product["price"])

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

Swap Values without a Temporary Variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   a = 10
   b = 20

   a, b = b, a

Language References
-------------------

- `Python data model <https://docs.python.org/3/reference/datamodel.html>`__
- `Built-in functions <https://docs.python.org/3/library/functions.html>`__
- `PEP 8 style guide <https://peps.python.org/pep-0008/>`__
