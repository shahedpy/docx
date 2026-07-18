Clear Logs
==========

.. code:: bash

   python manage.py shell


   from django.contrib.admin.models import LogEntry
   LogEntry.objects.all().delete()
