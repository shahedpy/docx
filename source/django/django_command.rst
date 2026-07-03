django-script
=============

- DIRECTORY: ``[app_name]/management/commands/[file_name.py]``
- COMMANDT: ``python manage.py [file_name]``

.. code:: bash

   from django.core.management.base import BaseCommand
   from Core.models import SourceModel, DestinationModel


   class Command(BaseCommand):
       help = "a help text"

       def handle(self, *args, **kwargs):
           source_data = SourceModel.objects.all()

           for user_profile in user_profiles:
               destination_data = DestinationModel()
               destination_data.name = source_data.name
               destination_data.save()

           self.stdout.write(self.style.SUCCESS("Data inserted successfully"))
