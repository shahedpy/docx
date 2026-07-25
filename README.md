# DOCX

DOCX is a Sphinx-based personal knowledge base for software engineering,
infrastructure, data, networking, and AI.

- Live site: [docx.shahedpy.me](https://docx.shahedpy.me)
- Documentation home: [`source/index.rst`](source/index.rst)
- Repository guidance: [`AGENTS.md`](AGENTS.md)

## Repository layout

```text
.
├── source/        Sphinx documentation and static assets
├── scripts/       Repository validation utilities
├── Makefile       Sphinx build entry point
└── requirements.txt
```

The canonical version of every published topic belongs under `source/`. Keep
one page for each topic and use Sphinx cross-references instead of maintaining
independent copies.

## Documentation map

| Area | Canonical entry point |
| --- | --- |
| Programming | [`source/programming/index.rst`](source/programming/index.rst) |
| Data structures and algorithms | [`source/dsa/index.rst`](source/dsa/index.rst) |
| Frontend | [`source/frontend/index.rst`](source/frontend/index.rst) |
| Backend | [`source/backend/index.rst`](source/backend/index.rst) |
| SQL | [`source/sql/index.rst`](source/sql/index.rst) |
| PostgreSQL | [`source/postgres/index.rst`](source/postgres/index.rst) |
| Networking | [`source/networking/index.rst`](source/networking/index.rst) |
| DevOps | [`source/devops/index.rst`](source/devops/index.rst) |
| AI | [`source/ai/index.rst`](source/ai/index.rst) |
| Tools and resources | [`source/tools/index.rst`](source/tools/index.rst) |

## Build locally

Create a virtual environment and install the pinned project dependencies:

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
```

Build the site:

```bash
make html SPHINXBUILD=venv/bin/sphinx-build
```

Run the complete local validation:

```bash
./dev.sh validate
```

The generated site is written to `build/html/`.

## Add or reorganize content

1. Search all of `source/` for the topic and related terminology.
2. Choose one canonical page under `source/`.
3. Merge related material instead of creating a duplicate page.
4. Add new pages to the nearest relevant Sphinx `toctree`.
5. Run `./dev.sh validate` before committing.
