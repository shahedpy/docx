FastAPI Inventory API
=====================

.. meta::
   :description: Build, run, verify, and prepare a small FastAPI inventory API for production.

.. figure:: assets/fastapi-topic-map.svg
   :alt: A virtual environment contains dependencies and environment configuration. Uvicorn accepts
         HTTP and loads main:app, calling FastAPI through ASGI. Requests pass middleware, typed
         validation, and route logic before response serialization. OpenAPI powers interactive docs;
         development reload is not a production setting.
   :align: center
   :width: 100%
   :class: topic-infographic

   An isolated environment runs the ASGI application and its typed endpoints.

Overview
--------

FastAPI is a Python framework for building HTTP APIs. It uses Python type
annotations to parse and validate input, and declared response models to
serialize output and describe response fields in OpenAPI. FastAPI supports
both synchronous ``def`` and asynchronous ``async def`` route handlers.

Start with a single JSON endpoint, then build an inventory API with typed
inputs, generated documentation, and local verification.

Prerequisites
-------------

- Python 3.11 or newer
- Familiarity with :ref:`Python functions <python-stage-2-control-flow-functions>`
  and :doc:`HTTP methods and status codes <../api_architecture>`

Create and activate a virtual environment:

.. code-block:: bash

   python -m venv .venv
   source .venv/bin/activate

On Windows PowerShell, activate it with:

.. code-block:: powershell

   .venv\Scripts\Activate.ps1

Install FastAPI with its standard dependencies, including the FastAPI CLI and
Uvicorn:

.. code-block:: bash

   python -m pip install "fastapi[standard]==0.165.1" "opentelemetry-api==1.45.2"

These versions keep FastAPI's logging call compatible with OpenTelemetry.
OpenTelemetry API 1.46.0 changed the optional arguments to ``get_logger`` to
keyword-only. See the `OpenTelemetry 1.46.0 release notes
<https://github.com/open-telemetry/opentelemetry-python/releases/tag/v1.46.0>`__.

Create the Application
----------------------

Create ``main.py`` in your project directory. These imports also cover the
inventory routes you will add below.

.. literalinclude:: examples/main.py
   :language: python
   :end-before: class ItemCreate

``@app.get("/")`` registers ``root`` for the ``GET`` method at the ``/``
path. When the route runs, FastAPI serializes the returned dictionary as JSON.

Run the Development Server
--------------------------

From the directory containing ``main.py``, run:

.. code-block:: bash

   fastapi dev main.py

Open ``http://127.0.0.1:8000/`` in a browser or use ``curl`` from a second terminal.

.. code-block:: bash

   curl -i http://127.0.0.1:8000/

Expect ``200 OK`` and this JSON body.

.. code-block:: json

   {"message": "Inventory API"}

The development command reloads the app when you save changes. You can also
start Uvicorn directly.

.. code-block:: bash

   uvicorn main:app --reload

For deployment settings, see :ref:`fastapi-production-checklist`.

.. _fastapi-typed-request-inputs:

Add Typed Inventory Routes
--------------------------

Append the code below to ``main.py`` or download the
:download:`complete example <examples/main.py>`.

.. literalinclude:: examples/main.py
   :language: python
   :start-at: class ItemCreate

.. figure:: assets/fastapi-request-inputs.svg
   :alt: GET /items/1 binds the path segment 1 to item_id as an integer.
         GET /items?limit=5 binds the query value 5 to limit as an integer.
         POST /items binds the JSON body to a Pydantic ItemCreate model.
   :align: center
   :width: 100%
   :class: topic-infographic

   A route declaration tells FastAPI where to read each input and how to validate it.

Path Parameters
~~~~~~~~~~~~~~~

``GET /items/{item_id}`` binds the matching URL segment to ``item_id``.
The ``int`` annotation converts ``/items/1`` to the integer ``1``. FastAPI
rejects ``/items/abc`` with ``422`` before ``get_item`` runs. When a valid ID
is absent from the inventory, the app returns ``404``.

Query Parameters
~~~~~~~~~~~~~~~~

``GET /items?search=key&limit=5`` reads the optional filter and result limit
from the query string. FastAPI treats these scalar parameters as query inputs
because their names do not appear in the route path. The defaults let callers
omit either parameter. Omitting ``limit`` uses ``20``. A query parameter
without a default is required. ``Query`` limits ``search`` to 50 characters
and ``limit`` to 1 through 100.

JSON Request Bodies
~~~~~~~~~~~~~~~~~~~

``POST /items`` takes a JSON body because ``payload`` is declared as a
Pydantic model. ``ItemCreate`` requires a non-empty name and a positive
numeric price. An unparseable price such as ``"abc"`` or a price of ``0``
returns ``422``. For a valid body, the handler assigns an ID, stores the item,
and returns ``201 Created`` with the declared ``Item`` response model.

The dictionary stores items for the lifetime of one process. The lock
protects shared state across FastAPI's synchronous handler threads. Use a
database with database-generated IDs and transactions to retain items across
restarts and share them across workers.

Verify Routes and Documentation
-------------------------------

With the development server running, open the generated API contract and its
two documentation views.

- ``http://127.0.0.1:8000/docs`` serves Swagger UI. Expand ``POST /items``,
  select **Try it out**, and send ``{"name":"Keyboard","price":49.99}`` to see
  the response status and body.
- ``http://127.0.0.1:8000/redoc`` serves the ReDoc reference view.
- ``http://127.0.0.1:8000/openapi.json`` serves the machine-readable schema used
  by both views. Check ``paths`` for the operations and ``components.schemas``
  for ``ItemCreate`` and ``Item``.

From another terminal, create an item and use the returned ID for the lookup.
The commands use ID ``1`` on a fresh process with no previous writes.

.. code-block:: bash

   curl -i -X POST http://127.0.0.1:8000/items \
     -H 'Content-Type: application/json' \
     -d '{"name":"Keyboard","price":49.99}'

   curl -i 'http://127.0.0.1:8000/items?search=key&limit=5'
   curl -i http://127.0.0.1:8000/items/1

Expect ``201 Created`` with the new item and its ID. Both GET requests return
``200 OK``. The list returns an array of matching items, and the lookup returns
a single item object.

Check validation and lookup failures using the same server. Use an unused
integer ID for the last command.

.. code-block:: bash

   curl -i http://127.0.0.1:8000/items/abc
   curl -i 'http://127.0.0.1:8000/items?limit=0'
   curl -i -X POST http://127.0.0.1:8000/items \
     -H 'Content-Type: application/json' \
     -d '{"name":"Keyboard","price":"abc"}'
   curl -i http://127.0.0.1:8000/items/999

The first three requests return ``422``. Each validation error includes a
location in ``detail``, such as ``["path", "item_id"]``, ``["query", "limit"]``,
or ``["body", "price"]``. The last request returns ``404`` with
``{"detail":"Item not found"}``.

.. figure:: assets/fastapi-path-validation.svg
   :alt: For GET /items/{item_id}, an invalid integer such as abc returns
         422 during validation. A valid but unknown ID such as 999 reaches
         the inventory lookup and returns 404.
   :align: center
   :width: 100%
   :class: topic-infographic

   The same route can fail during input validation or after the handler looks up the item.

Organize a Larger Application
-----------------------------

Keep route declarations thin as the service grows. A practical starting
layout is:

.. code-block:: text

   app/
   ├── __init__.py
   ├── main.py
   ├── api/
   │   ├── __init__.py
   │   └── items.py
   ├── models.py
   ├── schemas.py
   ├── services.py
   └── settings.py
   tests/
   └── test_items.py

Use ``APIRouter`` modules to group related endpoints, service modules for
business rules, and dependency injection for database sessions,
authentication, and shared configuration. Avoid putting every route, model,
and database operation in ``main.py``.

.. _fastapi-service-boundaries:

Request, service, and integration boundaries
--------------------------------------------

.. figure:: assets/fastapi-request-boundaries.svg
   :alt: A FastAPI route uses Pydantic and injected dependencies, calls a
         service that owns business rules, and returns a response model.
         The service uses separate adapters for storage and partner APIs.
   :align: center
   :width: 100%
   :class: topic-infographic

   The route translates HTTP, the service owns business rules, and adapters
   isolate the database and partner APIs.

For a production endpoint, define the REST resource, response shape, error
statuses, and any pagination or versioning rules before connecting consumers.
Use Pydantic request models at the route boundary and response models to
declare the public schema in OpenAPI. Use FastAPI's `dependencies
<https://fastapi.tiangolo.com/tutorial/dependencies/>`__ to supply request-scoped
resources such as an authenticated principal or a database session.

Keep business rules and transaction ownership in the service. Repositories can
use SQL or an ORM, and a partner adapter can translate its provider's payloads
and failures. Give upstream calls a timeout within the request budget. For
retriable writes, define an idempotency contract and test the repeated request
and the timeout case. When work must survive a process restart, persist a
job before returning ``202 Accepted`` and let a worker process it. Use
FastAPI's `BackgroundTasks
<https://fastapi.tiangolo.com/tutorial/background-tasks/>`__ for suitable
in-process work.

See :doc:`REST API Design Patterns <../rest_api_design_patterns>`,
:ref:`long-running API operations <api-long-running-async-operations>`, and
:doc:`API Testing <../../software_testing/api_testing/index>`.

Logging and Request Timing
--------------------------

Middleware can measure every request without repeating code in each route:

.. code-block:: python

   import logging
   from time import perf_counter

   from fastapi import Request

   logger = logging.getLogger("api.requests")


   @app.middleware("http")
   async def log_request(request: Request, call_next):
       started_at = perf_counter()
       try:
           response = await call_next(request)
       except Exception:
           logger.exception("Unhandled request error", extra={"path": request.url.path})
           raise

       duration_ms = (perf_counter() - started_at) * 1000
       logger.info(
           "Request completed",
           extra={
               "method": request.method,
               "path": request.url.path,
               "status_code": response.status_code,
               "duration_ms": round(duration_ms, 2),
           },
       )
       response.headers["X-Process-Time"] = f"{duration_ms / 1000:.6f}"
       return response

Configure structured logging in production. Do not log authorization headers,
cookies, passwords, access tokens, or complete request bodies by default.

Health Checks
-------------

Separate process health from dependency readiness:

.. code-block:: python

   @app.get("/health/live", include_in_schema=False)
   async def liveness() -> dict[str, str]:
       return {"status": "alive"}


   @app.get("/health/ready", include_in_schema=False)
   async def readiness() -> dict[str, str]:
       # Add short, bounded checks for required dependencies here.
       return {"status": "ready"}

Liveness should answer whether the process can serve requests. Readiness may
check required dependencies, such as a database, but those checks must have
short timeouts so a failing dependency does not exhaust the server. Return a
non-success status when the application should be removed from traffic.

.. _fastapi-production-checklist:

Production Checklist
--------------------

- Run with ``fastapi run main.py`` or an equivalent managed ASGI command;
  never enable reload.
- Put secrets in environment variables or a secret manager.
- Configure trusted origins, authentication, authorization, request-size
  limits, and rate limits.
- Use a durable database and a bounded connection pool.
- Add timeouts for outbound calls and retry only safe operations.
- Emit structured logs, request IDs, latency metrics, and error metrics.
- Test validation, authorization boundaries, failure paths, and the OpenAPI
  contract.
- Choose the number of workers according to the deployment platform. A
  container orchestrator may scale one process per container instead.

Troubleshooting
---------------

``fastapi: command not found``
   Activate the same virtual environment where ``fastapi[standard]`` was
   installed, then verify with ``python -m pip show fastapi``.

``Error loading ASGI app``
   In ``main:app``, ``main`` is the module and ``app`` is the FastAPI object.
   Run the command from the directory where that module is importable.

Port ``8000`` is already in use
   Stop the other process or choose another port with ``--port 8001``.

Changes are not reloaded
   Confirm the development command uses reload and that the edited file is
   inside the watched project directory.

Practice Projects and Related Topics
------------------------------------

- **Task API.** Add update and delete routes. Persist records in SQLite or
  :doc:`PostgreSQL <../../postgres/index>` and restrict access with
  :doc:`authentication and authorization <../../authentication/index>`.
- **Model inference API.** Add a typed ``POST /predict`` endpoint. See
  :doc:`production AI architecture and deployment <../../ai/production_deployment>`
  for health checks and hosting.
- **URL shortener.** Apply the :ref:`backend and system design guide <backend-and-system-design-topics>`
  to save a URL and redirect from a short code.
- **Weather API wrapper.** Call a public provider with a bounded timeout and
  return a stable response model. Use the :doc:`third-party API examples <../third_party_api_examples>`
  for integration patterns.

References
----------

- `FastAPI tutorial <https://fastapi.tiangolo.com/tutorial/>`__
- `First steps and automatic documentation <https://fastapi.tiangolo.com/tutorial/first-steps/>`__
- `Path parameters <https://fastapi.tiangolo.com/tutorial/path-params/>`__
- `Query parameters <https://fastapi.tiangolo.com/tutorial/query-params/>`__
- `Request body <https://fastapi.tiangolo.com/tutorial/body/>`__
- `Response models <https://fastapi.tiangolo.com/tutorial/response-model/>`__
- `Error handling <https://fastapi.tiangolo.com/tutorial/handling-errors/>`__
- `Middleware <https://fastapi.tiangolo.com/tutorial/middleware/>`__
- `Run a server manually <https://fastapi.tiangolo.com/deployment/manually/>`__
