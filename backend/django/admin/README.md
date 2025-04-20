# django admin

```python
@admin.register(ItemSite)
class ItemSiteAdmin(admin.ModelAdmin):
    list_display = ('id', 'smart_item', 'site')
    list_filter = ('site',)
    search_fields = ('smart_item__name', 'site__name')
    ordering = ('id',)
    list_display_links = ('id',)
    list_editable = ('site',)
    readonly_fields = ('created_at', 'last_updated', 'created_user')
    list_per_page = 20
    list_max_show_all = 100
    list_select_related = ('site', 'smart_item')
```
