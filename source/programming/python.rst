Python
======

Visual Summary
--------------

.. figure:: assets/python-topic-map.svg
   :alt: Python Import Resolution showing Import statement, Search path, Module load, Namespace binding, Use and verify
   :align: center
   :width: 100%
   :class: topic-infographic

   Packages organize modules under dotted names; avoiding wildcard imports keeps ownership
   visible.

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

Swap Values without a Temporary Variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   a = 10
   b = 20

   a, b = b, a
