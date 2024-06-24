```django
@admin.register(MODEL_NAME)
class MODEL_NAMEAdmin(admin.ModelAdmin/ImportExportModelAdmin):
    list_display = (
        'fields',
    )
    list_filter = (
        'created_user',
        'is_active',
        'parent',
    )
    search_fields = (
        'order',
        'display_order',
    )
    date_hierarchy = 'created_at'
```
