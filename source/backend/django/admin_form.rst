Admin Form
==========

Visual Summary
--------------

.. figure:: assets/admin-form-topic-map.svg
   :alt: Custom Form Inside Django Admin showing SiteConfig model, SiteAdminForm, Form initialization, SiteAdmin, Admin screen
   :align: center
   :width: 100%
   :class: topic-infographic

   Assigning form on ModelAdmin makes the custom validation and field settings active in admin.

.. code:: python

   class SiteAdminForm(forms.ModelForm):
       class Meta:
           model = SiteConfig
           fields = '__all__'

       def __init__(self, *args, **kwargs):
           super().__init__(*args, **kwargs)
           self.fields['title'].required = False


   @admin.register(SiteConfig)
   class SiteAdmin(admin.ModelAdmin):
       list_display = (
           'pk',
           "name",
           "title",
           "short_name",
           "domain",
           "is_active"
       )
       form = SiteAdminForm
       list_editable = ('name', 'short_name', 'domain', 'is_active', )
       list_display_links = ('pk', )
