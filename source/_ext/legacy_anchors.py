"""Preserve page-local fragments when section headings change."""

from docutils import nodes
from docutils.parsers.rst import Directive


class LegacyAnchor(Directive):
    """Reserve an old HTML ID without creating a global Sphinx label."""

    required_arguments = 1

    def run(self):
        target = nodes.target('', '', ids=[self.arguments[0]])
        self.state.document.note_explicit_target(target)
        return [target]


def setup(app):
    app.add_directive('legacy-anchor', LegacyAnchor)
    return {'version': '1.0', 'parallel_read_safe': True, 'parallel_write_safe': True}
