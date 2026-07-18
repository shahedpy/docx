Admin Form
==========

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
