FastAPI
=======

Visual Summary
--------------

.. figure:: assets/fastapi-topic-map.svg
   :alt: Run a FastAPI Application showing Virtual environment, Dependencies, Environment, Uvicorn, Request path
   :align: center
   :width: 100%
   :class: topic-infographic

   Reload is a development convenience; production should use an appropriate managed server
   configuration.

How to run
----------

1. Create and activate a virtual environment:

   .. code:: bash

      python -m venv venv
      source venv/bin/activate  # On Windows use `venv\Scripts\activate`

2. Install dependencies:

   .. code:: bash

      pip install -r requirements.txt

3. Set environment variables (optional):

   .. code:: bash

      export ENV=development  # or production

4. Run the FastAPI server:

   .. code:: bash

      uvicorn main:app --reload

   **Examples:** Logging, authentication, request modification.
