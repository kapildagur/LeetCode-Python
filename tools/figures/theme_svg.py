"""Add a dark theme to the PlantUML flow charts.

PlantUML writes its colours into the SVG, with no theme. This script adds a <style>
block that follows the reader's system setting. Each sibling of a .puml file, such as
M0002-brute-force.svg for M0002-brute-force.puml, gets the block.

Usage: python tools/figures/theme_svg.py ROOT

Running the script again replaces the block it wrote before, so the output is the same
however often it runs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

__all__ = ['add_dark_theme', 'main']

# The colours PlantUML writes, and the dark colour each one becomes.
ATTRIBUTE_RULES: tuple[tuple[str, str, str], ...] = (
    ('fill', '#F1F1F1', '#3c4043'),  # node and decision fills
    ('fill', '#000', '#f1f3f4'),  # text
    ('fill', '#181818', '#9aa0a6'),  # arrowheads
    ('fill', '#222', '#e8eaed'),  # start and stop markers
)
# Lines take their colour from the style attribute, so these rules need !important to
# override the inline declaration.
STYLE_RULES: tuple[tuple[str, str], ...] = (
    ('stroke:#181818', 'stroke:#9aa0a6'),
    ('stroke:#222', 'stroke:#e8eaed'),
)
LIGHT_SURFACE = '#FFFFFF'
DARK_SURFACE = '#1e1f22'
# The block starts after a newline and ends before one, so inserting and removing it
# leaves the document unchanged.
BLOCK = re.compile(
    r'\n<style id="dark-theme">.*?</style>\n<rect class="surface"[^>]*/>',
    re.DOTALL,
)


def _rules() -> str:
    attributes = ''.join(
        f'[{attr}="{light}"]{{{attr}:{dark}}}\n'
        for attr, light, dark in ATTRIBUTE_RULES
    )
    styles = ''.join(
        f'[style*="{light}"]{{{dark} !important}}\n' for light, dark in STYLE_RULES
    )
    return (
        f'.surface{{fill:{LIGHT_SURFACE}}}\n'
        '@media (prefers-color-scheme: dark) {\n'
        f'.surface{{fill:{DARK_SURFACE}}}\n'
        f'{attributes}{styles}'
        '}\n'
    )


def add_dark_theme(svg: str) -> str:
    """Return the SVG with the dark theme block, replacing any block from before.

    Raises ValueError when the document has no <defs/> to anchor the block on.
    """
    svg = BLOCK.sub('', svg)
    anchor = '<defs/>'
    if svg.count(anchor) != 1:
        raise ValueError('expected exactly one <defs/> element')
    block = (
        f'<style id="dark-theme">\n{_rules()}</style>\n'
        '<rect class="surface" x="0" y="0" width="100%" height="100%"/>'
    )
    return svg.replace(anchor, anchor + '\n' + block, 1)


def main(argv: list[str]) -> int:
    """Theme the SVG sibling of every .puml file under the root. Returns the status."""
    if len(argv) != 1:
        print('usage: theme_svg.py ROOT', file=sys.stderr)
        return 2
    root = Path(argv[0])
    failures = 0
    sources = sorted(root.rglob('*.puml'))
    for source in sources:
        target = source.with_suffix('.svg')
        try:
            target.write_text(
                add_dark_theme(target.read_text(encoding='utf-8')), encoding='utf-8'
            )
        except (OSError, ValueError) as error:
            print(f'{target}: {error}', file=sys.stderr)
            failures += 1
    print(f'themed {len(sources) - failures} of {len(sources)} flow chart(s)')
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
