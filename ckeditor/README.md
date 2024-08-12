```python
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'full',
        'extraPlugins': 'justify',
    },
}
```
```python
CKEDITOR_5_CONFIGS = {
    'default': {
        'language': 'en',
        'toolbar': [
            'sourceEditing', '|',
            'heading', '|',
            'bold', 'italic', 'underline', 'alignment', '|',
            'fontSize', 'fontFamily', 'fontColor', 'link',
            'fontBackgroundColor', '|',
            'bulletedList', 'numberedList', 'todoList', '|',
            'imageUpload', 'insertImage', 'insertTable', '|',
            'highlight', 'strikethrough', '|',
            'codeBlock', 'blockQuote', '|',
            'superscript', 'subscript', 'indent', 'outdent', 'mediaEmbed', '|',
            'removeFormat',
        ],
        'alignment': {
            'options': ['left', 'center', 'right', 'justify']
        },
        'table': {
            'contentToolbar': [
                'tableColumn', 'tableRow', 'mergeTableCells',
                'tableProperties', 'tableCellProperties']
        },
        'image': {
            'toolbar': [
                'imageTextAlternative', 'imageStyle:alignLeft',
                'imageStyle:full', 'imageStyle:alignRight'
            ],
            'styles': [
                'full',
                'alignLeft',
                'alignRight'
            ]
        },
        'heading': {
            'options': [
                {
                    'model': 'paragraph',
                    'title': 'Paragraph',
                    'class': 'ck-heading_paragraph'
                }, {
                    'model': 'heading1',
                    'view': 'h1',
                    'title': 'Heading 1',
                    'class': 'ck-heading_heading1'
                }, {
                    'model': 'heading2',
                    'view': 'h2',
                    'title': 'Heading 2',
                    'class': 'ck-heading_heading2'
                }, {
                    'model': 'heading3',
                    'view': 'h3',
                    'title': 'Heading 3',
                    'class': 'ck-heading_heading3'
                }, {
                    'model': 'heading4',
                    'view': 'h4',
                    'title': 'Heading 4',
                    'class': 'ck-heading_heading4'
                }, {
                    'model': 'heading5',
                    'view': 'h5',
                    'title': 'Heading 5',
                    'class': 'ck-heading_heading5'
                }, {
                    'model': 'heading6',
                    'view': 'h6',
                    'title': 'Heading 6',
                    'class': 'ck-heading_heading6'
                }
            ]
        },
        'list': {
            'properties': {
                'styles': 'true',
                'startIndex': 'true',
                'reversed': 'true',
            },
        },
    },
}
```
