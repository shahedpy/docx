Create a Custom Django Management Command
=========================================

Overview
--------

A custom management command adds a project-specific task to
``python manage.py``. Store the command in:

.. code-block:: text

   APP_NAME/
   └── management/
       ├── __init__.py
       └── commands/
           ├── __init__.py
           └── COMMAND_NAME.py

Implementation
--------------

.. code-block:: python

   from django.core.management.base import BaseCommand


   class Command(BaseCommand):
       help = "Describe what this command does."

       def handle(self, *args, **options):
           # Run the project-specific task here.
           self.stdout.write(self.style.SUCCESS("Command completed."))

Run the Command
---------------

Use the Python filename without the ``.py`` extension:

.. code-block:: bash

   python manage.py COMMAND_NAME

Verification
------------

Confirm that Django discovers the command:

.. code-block:: bash

   python manage.py help COMMAND_NAME

Related Topics
--------------

- :doc:`Django Management Commands <commands/index>`
