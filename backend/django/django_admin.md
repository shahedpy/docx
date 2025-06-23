```python
@admin.register(MODEL_NAME)
class MODEL_NAMEAdmin(admin.ModelAdmin/ImportExportModelAdmin):
    list_display = (
        'fields',
    )
    list_filter = (
        'field_1',
        'field_2',
    )
    search_fields = (
        'field_1',
        'field_2',
    )
    readonly_fields = (
        'field_1',
        'field_2',
    )
    ordering = (
        'field_1',
        'field_2',
    )
    list_editable = (
        'field_1',
        'field_2',
    )
    date_hierarchy = 'created_at'
    raw_id_fields = ('parent',)
```
