Clear Logs
==========

Visual Summary
--------------

.. figure:: assets/clear-logs-topic-map.svg
   :alt: Topic map of the key areas covered by Clear Logs
   :align: center
   :width: 100%

   Key concepts and workflows covered in Clear Logs.

.. code:: bash

   python manage.py shell


   from django.contrib.admin.models import LogEntry
   LogEntry.objects.all().delete()
