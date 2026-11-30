"""A "diagram" directive: show the source of a diagram and the SVG image blockdiag renders from it.

    .. diagram::

       blockdiag {
         A -> B;
       }

    .. diagram:: seqdiag

       seqdiag {
         A -> B;
       }

The argument is the module that renders the diagram (blockdiag by default, or seqdiag, actdiag, nwdiag,
packetdiag, rackdiag), as the --module option of the command line. The build fails when a diagram does not render,
which keeps the examples of the documentation working.
"""
import contextlib
import io
import re
import tempfile
from pathlib import Path

from docutils import nodes
from docutils.parsers.rst import Directive, directives

import blockdiag.command

# the texts are measured with this font, so that the images do not depend on the fonts of the machine
FONT = Path(__file__).resolve().parents[2] / 'tests' / 'VLGothic' / 'VL-Gothic-Regular.ttf'


def render(module, source):
    """Return the SVG image of a diagram, rendered the way the command line does."""
    with tempfile.TemporaryDirectory() as tmpdir:
        infile = Path(tmpdir, 'diagram.diag')
        outfile = Path(tmpdir, 'diagram.svg')
        infile.write_text(source, encoding='utf-8')

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            status = blockdiag.command.main([
                '-T', 'svg', '--nodoctype', '--no-external-images', '--module', module,
                '-f', str(FONT), '-o', str(outfile), str(infile),
            ])
        if status != 0:
            raise RuntimeError(stderr.getvalue().strip() or f'{module} exited with status {status}')

        svg = outfile.read_text(encoding='utf-8')

    # the image has a viewBox but no size: give it its natural width, the stylesheet keeps it in the page
    match = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    if match:
        svg = svg.replace('<svg ', f'<svg width="{match[1]}" height="{match[2]}" ', 1)

    return svg


class Diagram(Directive):
    has_content = True
    optional_arguments = 1
    option_spec = {
        'hide-source': directives.flag,
    }

    def run(self):
        module = self.arguments[0] if self.arguments else 'blockdiag'
        source = '\n'.join(self.content)

        try:
            svg = render(module, source)
        except Exception as exc:
            raise self.error(f'Could not render the {module} diagram: {exc}') from exc

        result = []
        if 'hide-source' not in self.options:
            literal = nodes.literal_block(source, source)
            literal['language'] = 'text'
            result.append(literal)
        result.append(nodes.raw('', f'<div class="diagram">{svg}</div>', format='html'))

        return result


def setup(app):
    app.add_directive('diagram', Diagram)

    return {'parallel_read_safe': True, 'parallel_write_safe': True}
