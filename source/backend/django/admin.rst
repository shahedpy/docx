Django Admin Configuration
==========================

Configure record lists, custom forms, and admin audit-log maintenance in
``admin.py``. The examples assume the named fields exist on your models.

Configure the Record List
-------------------------

.. figure:: assets/django-admin-topic-map.svg
   :alt: Registering a model with ModelAdmin creates a configurable admin list. An annotated browser
         list identifies displayed columns, search and filters, row links and editable fields, and
         related-object access. Configuration and permissions define what staff can view and edit.
   :align: center
   :width: 100%
   :class: topic-infographic

   ModelAdmin options shape the staff-facing record list.

.. code-block:: python

   from django.contrib import admin

   from .models import Item


   @admin.register(Item)
   class ItemAdmin(admin.ModelAdmin):
       list_display = ("id", "name", "site", "is_active", "created_at")
       list_display_links = ("id", "name")
       list_editable = ("site", "is_active")
       list_filter = ("site", "is_active")
       search_fields = ("name", "site__name")
       readonly_fields = ("created_at",)
       ordering = ("name", "id")
       date_hierarchy = "created_at"
       raw_id_fields = ("site",)
       list_select_related = ("site",)
       list_per_page = 20
       list_max_show_all = 100

Editable columns must appear in ``list_display`` and must not also be links
or read-only fields. ``raw_id_fields`` is useful for large related tables;
``list_select_related`` avoids a separate query for each displayed relation.

If the project uses ``django-import-export``, import ``ImportExportModelAdmin``
from ``import_export.admin`` and use it instead of ``admin.ModelAdmin`` as the
base class. Do not combine class names with a slash.

.. _django-admin-custom-form:

Customize an Admin Form
-----------------------

.. figure:: assets/admin-form-topic-map.svg
   :alt: SiteConfig supplies model fields to SiteAdminForm. The form marks title as optional, while
         the model must permit blank values too. SiteAdmin selects that form, which renders a
         staff-facing edit screen and saves validated data.
   :align: center
   :width: 100%
   :class: topic-infographic

   Model rules and the custom form both control admin validation.

Use a ``ModelForm`` when the admin needs field or validation customization.
The model must also permit an empty ``title`` (for example, ``blank=True``);
changing the form alone does not remove model validation.

.. code-block:: python

   from django import forms
   from django.contrib import admin

   from .models import SiteConfig


   class SiteAdminForm(forms.ModelForm):
       class Meta:
           model = SiteConfig
           fields = "__all__"

       def __init__(self, *args, **kwargs):
           super().__init__(*args, **kwargs)
           self.fields["title"].required = False


   @admin.register(SiteConfig)
   class SiteAdmin(admin.ModelAdmin):
       list_display = ("pk", "name", "title", "short_name", "domain", "is_active")
       form = SiteAdminForm
       list_editable = ("name", "short_name", "domain", "is_active")
       list_display_links = ("pk",)

.. _django-admin-clear-logs:

Delete Django Admin Log Entries
-------------------------------

.. figure:: assets/clear-logs-topic-map.svg
   :alt: In a project shell, inspect the active database and LogEntry row count. After reviewing the
         target and retaining required history, delete the chosen audit records. Count again to
         verify removal. Deletion is permanent without a backup.
   :align: center
   :width: 100%
   :class: topic-infographic

   This removes database audit rows, not application or system log files.

.. warning::

   This permanently removes Django admin audit history from the configured
   database. Check the active environment and retain a backup or export if
   that history is required. It does not clear application or system logs.

Open the project shell:

.. code-block:: bash

   python manage.py shell

Inspect the target database and row count before running the deletion:

.. code-block:: python

   from django.contrib.admin.models import LogEntry
   from django.db import connection

   print(connection.settings_dict["NAME"])
   print(LogEntry.objects.count())

After verifying the target, delete the entries and confirm the remaining count:

.. code-block:: python

   LogEntry.objects.all().delete()
   print(LogEntry.objects.count())

Verification
------------

Run ``python manage.py check``, then open the admin list and edit form using a
staff account. Verify filtering, permissions, editable columns, and validation.

References
----------

- `Django ModelAdmin options <https://docs.djangoproject.com/en/5.2/ref/contrib/admin/>`__
