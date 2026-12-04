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

Reload is a development convenience; production should use an appropriate managed server
configuration.

Goal: Build a working API, run it locally, and verify its generated
documentation.

Audience: Python developers who understand basic HTTP.

Time: 15-20 minutes.

Overview
--------

FastAPI is a Python framework for building APIs with standard type hints.
Those annotations drive request validation, response serialization, and the
generated OpenAPI documentation. This page covers a small application from
local setup through basic operational checks.

Prerequisites
-------------

- Python 3.10 or newer
- A virtual environment
- Basic HTTP and Python knowledge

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

   python -m pip install "fastapi[standard]"

Create the Application
----------------------

Create ``main.py``:

.. code-block:: python

   from itertools import count
   from threading import Lock
   from typing import Annotated

   from fastapi import FastAPI, HTTPException, Query, status
   from pydantic import BaseModel, Field

   app = FastAPI(title="Inventory API")


   class ItemCreate(BaseModel):
       name: str = Field(min_length=1, max_length=100)
       price: float = Field(gt=0)


   class Item(ItemCreate):
       id: int


   items: dict[int, Item] = {}
   item_ids = count(1)
   items_lock = Lock()


   @app.get("/")
   def root() -> dict[str, str]:
       return {"message": "Inventory API"}


   @app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
   def create_item(payload: ItemCreate) -> Item:
       with items_lock:
           item = Item(id=next(item_ids), **payload.model_dump())
           items[item.id] = item
       return item


   @app.get("/items", response_model=list[Item])
   def list_items(
       search: Annotated[str | None, Query(max_length=50)] = None,
       limit: Annotated[int, Query(ge=1, le=100)] = 20,
   ) -> list[Item]:
       with items_lock:
           result = list(items.values())
       if search:
           result = [item for item in result if search.lower() in item.name.lower()]
       return result[:limit]


   @app.get("/items/{item_id}", response_model=Item)
   def get_item(item_id: int) -> Item:
       with items_lock:
           item = items.get(item_id)
       if item is None:
           raise HTTPException(status_code=404, detail="Item not found")
       return item

This example shows the three main sources of request data:

- ``item_id`` is a path parameter.
- ``search`` and ``limit`` are query parameters.
- ``payload`` is a JSON request body validated by Pydantic.

The in-memory dictionary is for demonstration only. Use a database for data
that must survive process restarts or be shared between workers. The lock
protects this process's shared state across FastAPI's synchronous handler
threads. Production handlers need database-generated IDs and transactions;
a Python lock does not coordinate multiple processes.

Run the Development Server
--------------------------

From the directory containing ``main.py``, run:

.. code-block:: bash

   fastapi dev main.py

The development command enables automatic reload. Uvicorn can also run the
application directly:

.. code-block:: bash

   uvicorn main:app --reload

Do not use ``--reload`` in production.

Verify Routes and Documentation
-------------------------------

Open these URLs after the server starts:

- ``http://127.0.0.1:8000/docs`` for Swagger UI
- ``http://127.0.0.1:8000/redoc`` for ReDoc
- ``http://127.0.0.1:8000/openapi.json`` for the OpenAPI schema

Exercise the API from another terminal:

.. code-block:: bash

   curl http://127.0.0.1:8000/

   curl -X POST http://127.0.0.1:8000/items \
     -H 'Content-Type: application/json' \
     -d '{"name":"Keyboard","price":49.99}'

   curl 'http://127.0.0.1:8000/items?search=key&limit=10'
   curl http://127.0.0.1:8000/items/1

Expected behavior:

- Valid requests return JSON matching the declared response model.
- Invalid data, such as a non-positive price, returns ``422``.
- An unknown item ID returns ``404``.

Expected response for the first request:

.. code-block:: json

   {"message": "Inventory API"}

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

References
----------

- `FastAPI tutorial <https://fastapi.tiangolo.com/tutorial/>`__
- `Request body <https://fastapi.tiangolo.com/tutorial/body/>`__
- `Response models <https://fastapi.tiangolo.com/tutorial/response-model/>`__
- `Error handling <https://fastapi.tiangolo.com/tutorial/handling-errors/>`__
- `Middleware <https://fastapi.tiangolo.com/tutorial/middleware/>`__
- `Run a server manually <https://fastapi.tiangolo.com/deployment/manually/>`__
