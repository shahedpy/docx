# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'DOCX'
copyright = '2025–2026, Shahed Mohammad Hridoy'
author = 'Shahed Mohammad Hridoy'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / '_ext'))
extensions = ['infographics', 'legacy_anchors']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', '**/.DS_Store']


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_logo = '_static/docx_mark.svg'
html_favicon = html_logo
html_static_path = ['_static']
html_css_files = ['custom.css']
html_js_files = ['custom.js']
html_show_sphinx = False
html_show_sourcelink = False
html_meta = {
    'description': (
        'Practical technical guides for programming, web development, '
        'infrastructure, data, networking, AI, and developer workflows.'
    ),
}

# Theme options
html_theme_options = {
    'navigation_depth': 3,
    'collapse_navigation': True,
    'sticky_navigation': True,
    'includehidden': True,
    'titles_only': True,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': True,
}

# GitHub Pages configuration
html_baseurl = 'https://docx.hridoy.com.bd/'
html_extra_path = ['_static/.nojekyll']


def _set_page_metadata(app, pagename, templatename, context, doctree):
    """Expose an absolute canonical URL to the HTML templates."""
    target = app.builder.get_target_uri(pagename)
    if target == 'index.html':
        target = ''
    elif target.endswith('/index.html'):
        target = target[:-len('index.html')]
    context['canonical_url'] = html_baseurl.rstrip('/') + '/' + target


def setup(app):
    app.connect('html-page-context', _set_page_metadata)
    return {'version': release}


# External checking is opt-in; keep ordinary builds deterministic and offline.
linkcheck_timeout = 10
linkcheck_retries = 1
linkcheck_workers = 10
# The linkcheck builder does not generate the HTML search route. The strict
# HTML validator checks this local target in the built website instead.
linkcheck_ignore = [r'^search\.html$']
