"""Generate readable mobile text views from the canonical SVG figure assets."""

from html import escape
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from docutils import nodes


def diagram_text(root):
    """Retain the SVG's explanation, label order, and typographic hierarchy."""
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    description = root.findtext("svg:desc", namespaces=namespace)
    labels = []
    for label in root.findall(".//svg:text", namespace):
        # Preserve line breaks in multiline labels, steps, and code samples.
        text = "<br>".join(
            escape(part.strip()) for part in label.itertext() if part.strip()
        )
        if not text:
            continue
        weight = label.get("font-weight", "400")
        if weight in {"bold", "bolder"} or (weight.isdigit() and int(weight) >= 600):
            text = f"<strong>{text}</strong>"
        labels.append(f"<li>{text}</li>")
    if not labels:
        return ""
    explanation = f"<p>{escape(description.strip())}</p>" if description else ""
    return (
        '<details class="infographic-text">'
        '<summary>Read diagram text</summary>'
        f'{explanation}<ul>{"".join(labels)}</ul></details>'
    )


def add_diagram_text(app, doctree, _docname):
    if app.builder.format != "html":
        return
    for figure in doctree.findall(nodes.figure):
        image = next(figure.findall(nodes.image), None)
        if image is None:
            continue
        uri = image.get("uri", "")
        if not uri.endswith(".svg") or "://" in uri:
            continue
        # Local image URIs have been normalized relative to the Sphinx source.
        path = Path(app.srcdir) / uri
        if not path.is_file():
            continue  # Sphinx reports missing images through its usual warning.
        text = diagram_text(ET.parse(path).getroot())
        if text:
            # A sibling also supports figures without captions; the HTML5
            # writer treats any extra child as part of a figcaption.
            figure.parent.insert(
                figure.parent.index(figure) + 1, nodes.raw("", text, format="html")
            )


def setup(app):
    app.connect("doctree-resolved", add_diagram_text)
    app.connect("build-finished", write_navigation_manifest)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}


def write_navigation_manifest(app, exception):
    """Expose resolved navigation without requiring validators to unpickle it."""
    if exception is not None or app.builder.format != "html":
        return
    manifest = {
        "root": app.config.root_doc,
        "documents": sorted(app.env.found_docs),
        "children": app.env.toctree_includes,
        "orphans": sorted(
            name for name, metadata in app.env.metadata.items() if "orphan" in metadata
        ),
    }
    (Path(app.outdir) / "navigation.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8"
    )
