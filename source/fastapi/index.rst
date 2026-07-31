FastAPI
=======

Visual Summary
--------------

.. figure:: assets/fastapi-topic-map.svg
   :alt: Topic map of the key areas covered by FastAPI
   :align: center
   :width: 100%

   Key concepts and workflows covered in FastAPI.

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
