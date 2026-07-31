Clear Logs
==========

Visual Summary
--------------

.. figure:: assets/clear-logs-topic-map.svg
   :alt: Delete Django Admin Log Entries showing Open shell, Import LogEntry, Select all logs, Delete, Verify
   :align: center
   :width: 100%
   :class: topic-infographic

   This is destructive: deleting LogEntry rows removes audit history and cannot be undone
   without a backup.

.. code:: bash

   python manage.py shell


   from django.contrib.admin.models import LogEntry
   LogEntry.objects.all().delete()
