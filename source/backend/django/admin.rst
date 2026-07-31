django admin
============

Visual Summary
--------------

.. figure:: assets/django-admin-topic-map.svg
   :alt: Configure a Django Admin List showing Registered model, Visible data, Find records, Edit efficiently
   :align: center
   :width: 100%
   :class: topic-infographic

   Admin options control what staff can see, search, and edit without building a separate UI.

.. code:: python

   @admin.register(MODEL_NAME)
   # ImportExportModelAdmin
   class MODEL_NAMEAdmin(admin.ModelAdmin/ImportExportModelAdmin):
       list_display = ('field_1', 'field_2')
       list_filter = ('field_1', 'field_2')
       search_fields = ('field_1', 'field_2', 'field_3__parent_field')
       readonly_fields = ('field_1', 'field_2')
       ordering = ('field_1', 'field_2')
       list_editable = ('field_1', 'field_2')
       date_hierarchy = 'created_at'
       raw_id_fields = ('field_1',)

       list_display_links = ('id',)
       list_editable = ('site',)
       list_per_page = 20
       list_max_show_all = 100
       list_select_related = ('site', 'smart_item')
