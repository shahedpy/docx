Project Structure
=================

The repository is transitioning from a Markdown-first organization to a
Sphinx-first documentation tree.

Canonical documentation lives in `source/`.

Key paths
---------

- `source/index.rst`: main documentation home
- `source/<section>/index.rst`: section landing pages
- `source/<section>/*.rst`: topic pages for each section

Legacy material
---------------

Older Markdown files still exist at the repository root and in topic folders.
They are being migrated into `source/` over time so that the Sphinx build stays
the single source of truth.
