# DOCX

DOCX is a Sphinx documentation project for practical software engineering notes.
The long-term goal is to keep the canonical documentation under `source/` in
reStructuredText (`.rst`) format.

## Current Canonical Entry Points

- [Main docs home](source/index.rst)
- [Project overview](source/README.rst)
- [Project structure](source/STRUCTURE.rst)

## Main Categories

| Category | Entry Point |
|----------|-------------|
| Programming | [source/programming/index.rst](source/programming/index.rst) |
| Tools | [source/tools/index.rst](source/tools/index.rst) |
| Frontend | [source/frontend/index.rst](source/frontend/index.rst) |
| Backend | [source/backend/index.rst](source/backend/index.rst) |
| Networking | [source/networking/index.rst](source/networking/index.rst) |
| DevOps | [source/devops/index.rst](source/devops/index.rst) |
| AI | [source/ai/index.rst](source/ai/index.rst) |
| Ideas | [source/ideas/index.rst](source/ideas/index.rst) |

## Migration Notes

- New documentation should be added under `source/`.
- Existing Markdown files in the legacy tree can be migrated gradually.
- Keep the Sphinx toctrees aligned with the files that actually exist under
  `source/` so the build stays clean.
