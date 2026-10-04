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
extensions = ['infographics']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', '**/.DS_Store']


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

# html_theme = 'alabaster'
html_theme = "sphinx_rtd_theme"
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
    'prev_next_buttons_location': 'both',
    'style_external_links': True,
}

# GitHub Pages configuration
html_baseurl = 'https://docx.shahedpy.me/'
html_extra_path = ['_static/.nojekyll']

# External checking is opt-in; keep ordinary builds deterministic and offline.
linkcheck_timeout = 10
linkcheck_retries = 1
linkcheck_workers = 10
# The linkcheck builder does not generate the HTML search route. The strict
# HTML validator checks this local target in the built website instead.
linkcheck_ignore = [r'^search\.html$']
