# DOCX

DOCX is a Sphinx-based personal knowledge base for software engineering,
infrastructure, data, networking, and AI.

- Live site: [docx.hridoy.com.bd](https://docx.hridoy.com.bd)
- Documentation home: [`source/index.rst`](source/index.rst)
- Repository guidance: [`AGENTS.md`](AGENTS.md)

## Repository layout

```text
.
├── source/        Sphinx documentation and static assets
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
| Git | [`source/git/index.rst`](source/git/index.rst) |
| Data structures and algorithms | [`source/dsa/index.rst`](source/dsa/index.rst) |
| Software engineering | [`source/software_engineering/index.rst`](source/software_engineering/index.rst) |
| Networking | [`source/networking/index.rst`](source/networking/index.rst) |
| Frontend | [`source/frontend/index.rst`](source/frontend/index.rst) |
| SQL | [`source/sql/index.rst`](source/sql/index.rst) |
| PostgreSQL | [`source/postgres/index.rst`](source/postgres/index.rst) |
| Backend | [`source/backend/index.rst`](source/backend/index.rst) |
| DevOps | [`source/devops/index.rst`](source/devops/index.rst) |
| System analysis and design | [`source/system_analysis_and_design/index.rst`](source/system_analysis_and_design/index.rst) |
| AI | [`source/ai/index.rst`](source/ai/index.rst) |
| Project practice | [`source/ideas/index.rst`](source/ideas/index.rst) |
| Tools and resources | [`source/resources/index.rst`](source/resources/index.rst) |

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

`make html` writes to `build/html/`. Strict validation uses a fresh build,
checks local HTML links, anchors, heading semantics, navigation reachability,
and SVG metadata and references, and writes the verified
site to `build/html-strict/`. This prevents removed pages from surviving in the
validation output.

### Page visit counts

The footer reads live counts from GoatCounter. If the request fails or times out,
it displays: "Page visits: Unavailable. An ad blocker or privacy setting may be
blocking the count." This explains a possible cause without claiming to detect
an ad blocker. Tracking stays subject to the visitor's browser settings.

Builds remain offline; there are no saved-count files or scheduled count refreshes.

SVG figures fit their content column at every screen width. A collapsible "Read diagram text" view exposes descriptions and labels
at normal reading size on all devices. The `infographics` Sphinx extension generates this view
directly from each SVG; edit the SVG rather than maintaining a separate
transcription.

Check external links separately when network access is available:

```bash
./dev.sh linkcheck
```

Review `build/linkcheck/output.txt`; authentication, bot blocking, rate limits,
and temporary outages need investigation before removing a saved reference.

## Add or reorganize content

1. Search all of `source/` for the topic and related terminology.
2. Choose one canonical page under `source/`.
3. Merge related material instead of creating a duplicate page.
4. Add new pages to the nearest relevant Sphinx `toctree`.
5. Run `./dev.sh validate` before committing.
