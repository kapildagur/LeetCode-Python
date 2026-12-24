"""A small SVG writer. It uses only the standard library.

Coordinates are in user units, with y growing downwards. Text width is an estimate,
because the library does not measure fonts. The estimate is wide enough for the
sans-serif fonts that browsers use for the figures.

Every figure carries a dark theme in its own <style> block. The block follows the
reader's system setting through prefers-color-scheme, so the same file reads well in
both schemes.
"""

from __future__ import annotations

from html import escape

from .style import CURVE, DARK_OVERRIDES, DARK_SURFACE, EDGE

__all__ = ['Canvas', 'text_width']

CHAR_WIDTH = 0.62  # average glyph width, as a fraction of the font size
FONT = 'Helvetica, Arial, sans-serif'
LIGHT_SURFACE = '#ffffff'


def text_width(value: str, size: float) -> float:
    """Estimate the rendered width of a string at a font size."""
    return len(value) * size * CHAR_WIDTH


def _num(value: float) -> str:
    return f'{value:.1f}'


def _theme_css() -> str:
    """The surface colour for both schemes, and the dark replacement of each colour.

    The light rules are written with attribute selectors that match the colour the
    element was drawn with. The dark rules replace them inside the media query only.
    """
    rules = ''.join(
        f'{element}[{attr}="{light}"]{{{attr}:{dark}}}\n'
        for element, attr, light, dark in DARK_OVERRIDES
    )
    return (
        f'.surface{{fill:{LIGHT_SURFACE}}}\n'
        '@media (prefers-color-scheme: dark) {\n'
        f'.surface{{fill:{DARK_SURFACE}}}\n'
        f'{rules}'
        '}\n'
    )


class Canvas:
    """Collects SVG elements and writes one SVG document."""

    def __init__(self, width: float, height: float, *, title: str = '') -> None:
        """Start an empty canvas. The title is the accessible name of the figure."""
        self.width = width
        self.height = height
        self.title = title
        self._elements: list[str] = []

    def rect(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        *,
        fill: str = LIGHT_SURFACE,
        stroke: str = EDGE,
        stroke_width: float = 1.0,
        radius: float = 0.0,
        dashed: bool = False,
    ) -> None:
        dash = ' stroke-dasharray="5 3"' if dashed else ''
        self._elements.append(
            f'<rect x="{_num(x)}" y="{_num(y)}" width="{_num(width)}" '
            f'height="{_num(height)}" rx="{_num(radius)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{_num(stroke_width)}"{dash}/>'
        )

    def circle(
        self,
        cx: float,
        cy: float,
        radius: float,
        *,
        fill: str = LIGHT_SURFACE,
        stroke: str = EDGE,
        stroke_width: float = 1.0,
        dashed: bool = False,
    ) -> None:
        dash = ' stroke-dasharray="5 3"' if dashed else ''
        self._elements.append(
            f'<circle cx="{_num(cx)}" cy="{_num(cy)}" r="{_num(radius)}" '
            f'fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{_num(stroke_width)}"{dash}/>'
        )

    def text(
        self,
        x: float,
        y: float,
        value: str,
        *,
        size: float = 14.0,
        fill: str = '#202124',
        bold: bool = False,
        anchor: str = 'middle',
    ) -> None:
        weight = ' font-weight="bold"' if bold else ''
        self._elements.append(
            f'<text x="{_num(x)}" y="{_num(y)}" font-family="{FONT}" '
            f'font-size="{_num(size)}" fill="{fill}" text-anchor="{anchor}"'
            f'{weight} dominant-baseline="central">{escape(str(value))}</text>'
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        stroke: str = EDGE,
        width: float = 1.6,
        dashed: bool = False,
        arrow: bool = False,
    ) -> None:
        dash = ' stroke-dasharray="6 4"' if dashed else ''
        marker = ' marker-end="url(#arrow)"' if arrow else ''
        self._elements.append(
            f'<line x1="{_num(x1)}" y1="{_num(y1)}" x2="{_num(x2)}" '
            f'y2="{_num(y2)}" stroke="{stroke}" stroke-width="{_num(width)}"'
            f'{dash}{marker}/>'
        )

    def curve(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        bend: float,
        *,
        stroke: str = CURVE,
    ) -> None:
        """A dashed arc from (x1, y1) to (x2, y2).

        The arc bends upwards for a positive `bend` and downwards for a negative one.
        """
        mid_x = (x1 + x2) / 2
        control_y = min(y1, y2) - bend
        self._elements.append(
            f'<path d="M {_num(x1)} {_num(y1)} Q {_num(mid_x)} {_num(control_y)} '
            f'{_num(x2)} {_num(y2)}" fill="none" stroke="{stroke}" stroke-width="1.6" '
            'stroke-dasharray="6 4" marker-end="url(#arrow)"/>'
        )

    def to_svg(self) -> str:
        """Return the complete SVG document, named by its title for screen readers."""
        label = ''
        title = ''
        if self.title:
            label = f' role="img" aria-label="{escape(self.title, quote=True)}"'
            title = f'<title>{escape(self.title)}</title>\n'
        return (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{_num(self.width)}" '
            f'height="{_num(self.height)}" viewBox="0 0 {_num(self.width)} '
            f'{_num(self.height)}"{label}>\n'
            f'{title}'
            f'<style>\n{_theme_css()}</style>\n'
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{EDGE}"/></marker></defs>\n'
            '<rect class="surface" width="100%" height="100%"/>\n'
            + '\n'.join(self._elements)
            + '\n</svg>\n'
        )
