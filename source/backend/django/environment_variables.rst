.. _django-environment-variables:

Configure Django Settings with python-decouple
==============================================

Separate sensitive credentials, environment flags, and network host permissions
from application code. Following the Twelve-Factor App methodology, configuration
varies across deployments (development, staging, production) while code remains
identical.

Hardcoding secrets such as ``SECRET_KEY`` or broad network configurations directly
in ``config/settings.py`` risks accidental credential exposure in version control
and breaks portability across deployment targets. The ``python-decouple`` package
provides a clean mechanism to read settings from environment variables or a local
``.env`` file with automatic type casting.

Prerequisites
-------------

- A working Django project (see :doc:`quick_start`).
- An activated Python virtual environment.
- Access to the project root directory containing ``manage.py``.

Install python-decouple
-----------------------

Install the package within your active virtual environment:

.. code-block:: bash

   python -m pip install python-decouple

Define Environment Variables in .env
------------------------------------

Create a ``.env`` file in the project root directory alongside ``manage.py``:

.. code-block:: ini

   SECRET_KEY='django-insecure-qr^!$+5m)7s2u4v@#hv1!o0gjwd7-mnguw^y7n6#=93si2+zd&'
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1,10.0.2.2

Key settings explained:

- ``SECRET_KEY``: The cryptographic salt used for signing sessions, CSRF
  tokens, and passwords. For local development, use the development key generated
  by ``startproject`` (typically prefixed with ``django-insecure-``). Wrap the
  value in quotes when it contains symbols like ``#`` or ``^`` so parsers do not
  treat them as comments. In production, always generate a unique, cryptographically
  strong secret key and store it outside source control.
- ``DEBUG``: Set to ``True`` for local debugging. Always set to ``False`` in
  production environments to prevent revealing sensitive stack traces.
- ``ALLOWED_HOSTS``: A comma-separated list of host and domain names that Django
  will serve:

  - ``localhost`` and ``127.0.0.1``: Support desktop web browser development.
  - ``10.0.2.2``: The special IP alias used by the official Android Studio
    emulator to access the host machine's loopback interface.

.. note::

   When developing mobile applications with Flutter, React Native, or native
   Android, the Android emulator runs inside its own virtual network. The IP
   ``127.0.0.1`` inside the emulator points to the emulator device itself, not
   your computer. The alias ``10.0.2.2`` routes directly to the development
   host machine running Django.

Update settings.py
------------------

Import ``config`` and ``Csv`` from ``decouple`` near the top of
``config/settings.py``:

.. code-block:: python

   from decouple import Csv, config

Replace hardcoded values with decoupled lookups:

.. code-block:: python

   # Read SECRET_KEY from the environment.
   # If missing, python-decouple raises an UndefinedValueError.
   SECRET_KEY = config("SECRET_KEY")

   # Cast strings ('True', 'False', '1', '0') to real Python booleans.
   DEBUG = config("DEBUG", default=False, cast=bool)

   # Split comma-separated string into a Python list of strings.
   ALLOWED_HOSTS = config(
       "ALLOWED_HOSTS",
       default="127.0.0.1,localhost",
       cast=Csv(),
   )

Why Type Casting Matters
~~~~~~~~~~~~~~~~~~~~~~~~

Standard environment lookups via ``os.getenv`` return string values:

- In raw Python, ``bool("False")`` evaluates to ``True`` because non-empty
  strings are truthy.
- Decouple's ``cast=bool`` correctly parses ``True``, ``true``, ``1``, ``yes``
  as ``True``, and ``False``, ``false``, ``0``, ``no`` as ``False``.
- The ``cast=Csv()`` helper splits comma-separated strings (for example,
  ``"localhost,127.0.0.1,10.0.2.2"``) into a list of strings and trims
  surrounding whitespace automatically.

Additional Type Casting Examples
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cast integers, floats, or custom parsers for common configurations:

.. code-block:: python

   # Integer casting
   CACHE_TIMEOUT = config("CACHE_TIMEOUT", default=300, cast=int)

   # Custom choices validation
   from decouple import Choices

   LOG_LEVEL = config(
       "LOG_LEVEL",
       default="INFO",
       cast=Choices(["DEBUG", "INFO", "WARNING", "ERROR"]),
   )

Protect Secrets in Version Control
----------------------------------

Never commit a populated ``.env`` file containing secrets to version control.
Add ``.env`` to your repository's ``.gitignore`` file:

.. code-block:: text

   .env
   .env.*
   !.env.example

Create a sanitized ``.env.example`` template file to document required keys for
collaborators:

.. code-block:: ini

   # .env.example - Copy to .env and adjust for local environment
   DEBUG=False
   SECRET_KEY=YOUR_DEVELOPMENT_SECRET_KEY
   ALLOWED_HOSTS=127.0.0.1,localhost

Verification
------------

1. Verify Django configuration syntax:

   .. code-block:: bash

      python manage.py check

2. Start the development server bound to all interfaces for emulator testing:

   .. code-block:: bash

      python manage.py runserver 0.0.0.0:8000

3. Verify request routing with standard loopback:

   .. code-block:: bash

      curl -I http://127.0.0.1:8000/

4. Simulate an incoming request from an Android emulator using the ``10.0.2.2``
   host header:

   .. code-block:: bash

      curl -H "Host: 10.0.2.2:8000" -I http://127.0.0.1:8000/

   The command should return a standard HTTP response (such as ``200 OK`` or
   ``404 Not Found`` for unconfigured root routes) rather than ``400 Bad Request
   (DisallowedHost)``.

Troubleshooting
---------------

UndefinedValueError for SECRET_KEY
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

.. code-block:: text

   decouple.UndefinedValueError: SECRET_KEY not found. Declare it as envvar or define a default value.

**Solution:**

Add ``SECRET_KEY`` to your ``.env`` file or pass it as an environment variable.
Do not provide a fallback default for production secret keys in source code.

DisallowedHost (HTTP 400 Bad Request)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

.. code-block:: text

   Invalid HTTP_HOST header: '10.0.2.2:8000'. You may need to add '10.0.2.2' to ALLOWED_HOSTS.

**Solution:**

Ensure ``10.0.2.2`` is included in ``ALLOWED_HOSTS`` in your ``.env`` file:

.. code-block:: ini

   ALLOWED_HOSTS=localhost,127.0.0.1,10.0.2.2

Restart the Django development server after modifying ``.env``.

DEBUG Remains True When Set to False
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Symptom:**

Setting ``DEBUG=False`` in ``.env`` still results in debug mode being active.

**Solution:**

Ensure the ``cast=bool`` parameter is present on the ``config()`` call:

.. code-block:: python

   DEBUG = config("DEBUG", default=False, cast=bool)

Without ``cast=bool``, the string ``"False"`` is treated as a truthy string.

Related Topics
--------------

- :doc:`quick_start`
- :doc:`application_directory`
- :doc:`modules`
- :ref:`django-vapt-checklist`
- :doc:`../../devops/centos`
