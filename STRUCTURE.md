# Repository Structure

This repository is in the middle of a documentation migration from a mixed
Markdown tree to a Sphinx-first tree.

## Canonical Documentation

- `source/` is the primary documentation source tree.
- `source/index.rst` is the main home page.
- `source/<section>/index.rst` files are section landing pages.
- `source/<section>/*.rst` files are topic pages.

## Legacy Content

The root-level topic directories still contain a lot of older Markdown content.
Those files remain available during the migration, but new and reorganized
content should be written in `source/`.

## Build Notes

Use the Sphinx build as the source of truth for organization decisions. When a
page is added to `source/`, make sure it is linked from the relevant section
index so it becomes discoverable in the documentation navigation.
