"""A walk: a numbered sequence of steps, each drawn as a view, joined by arrows.

Each step shows its caption and note on the left and its view on the right. An arrow
runs from one step to the next, with the transition text beside it.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from .style import EDGE, INK, MUTED, fill_for
from .svg import Canvas, text_width
from .views import View

MARGIN = 24.0
TITLE_SIZE = 18.0
TITLE_H = 36.0
BADGE_R = 13.0
TEXT_X = MARGIN + 2 * BADGE_R + 12.0  # where caption text starts
CAPTION_W = 320.0  # width of the caption column, badge included
TEXT_W = CAPTION_W - (TEXT_X - MARGIN) - 12.0  # width available to wrapped text
CAPTION_SIZE = 14.0
CAPTION_LINE = 19.0
NOTE_SIZE = 12.0
NOTE_LINE = 16.0
NOTE_GAP = 4.0
COLUMN_GAP = 28.0  # between the caption column and the view column
ROW_GAP = 44.0  # room for the arrow and its transition text
LEGEND_SIZE = 12.0


@dataclass(frozen=True, slots=True)
class Step:
    """One step of a walk. transition is the text on the arrow to the next step."""

    caption: str
    view: View
    note: str = ''
    transition: str = ''


@dataclass(frozen=True, slots=True)
class Walk:
    """A titled sequence of steps. The legend holds (role, label) pairs for the foot."""

    title: str
    steps: Sequence[Step]
    legend: Sequence[tuple[str, str]] = ()

    def __post_init__(self) -> None:
        if not self.steps:
            raise ValueError('a walk needs at least one step')
        for role, _ in self.legend:
            fill_for(role)  # raises ValueError for an unknown role

    def to_svg(self) -> str:
        """Return the walk as one SVG document."""
        rows, width, height = _layout(self)
        canvas = Canvas(width, height, title=self.title)
        canvas.text(
            MARGIN,
            MARGIN + TITLE_H / 2,
            self.title,
            size=TITLE_SIZE,
            bold=True,
            anchor='start',
        )
        for number, row in enumerate(rows, start=1):
            _draw_row(canvas, number, row)
            if number < len(rows):
                _draw_arrow(canvas, row, rows[number], row.step.transition)
        legend_top = rows[-1].top + rows[-1].height + ROW_GAP / 2
        _draw_legend(canvas, self.legend, legend_top)
        return canvas.to_svg()


@dataclass(frozen=True, slots=True)
class _Row:
    """A laid-out step: its position, its wrapped text and its view width."""

    step: Step
    top: float
    height: float
    caption_lines: list[str]
    note_lines: list[str]
    view_width: float


def wrap(text: str, width: float, size: float) -> list[str]:
    """Split text into lines that fit the width, by the estimate of text_width.

    A single word wider than the width keeps its own line.
    """
    words = text.split()
    if not words:
        return []
    lines = [words[0]]
    for word in words[1:]:
        candidate = f'{lines[-1]} {word}'
        if text_width(candidate, size) <= width:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines


def _layout(walk: Walk) -> tuple[list[_Row], float, float]:
    """Place each row and return the rows with the canvas width and height."""
    rows: list[_Row] = []
    top = MARGIN + TITLE_H + 12.0
    widest_view = 0.0
    for step in walk.steps:
        caption_lines = wrap(step.caption, TEXT_W, CAPTION_SIZE)
        note_lines = wrap(step.note, TEXT_W, NOTE_SIZE)
        text_h = len(caption_lines) * CAPTION_LINE
        if note_lines:
            text_h += NOTE_GAP + len(note_lines) * NOTE_LINE
        view_w, view_h = step.view.size()
        widest_view = max(widest_view, view_w)
        height = max(text_h, view_h)
        rows.append(_Row(step, top, height, caption_lines, note_lines, view_w))
        top += height + ROW_GAP
    last_bottom = rows[-1].top + rows[-1].height
    width = MARGIN + CAPTION_W + COLUMN_GAP + widest_view + MARGIN
    width = max(width, text_width(walk.title, TITLE_SIZE) + 2 * MARGIN)
    height = last_bottom + MARGIN
    if walk.legend:
        legend_w = _legend_width(walk.legend)
        width = max(width, legend_w + 2 * MARGIN)
        height = last_bottom + ROW_GAP / 2 + 16.0 + MARGIN
    return rows, width, height


def _draw_row(canvas: Canvas, number: int, row: _Row) -> None:
    """Draw the badge, the caption and note, and the view of one step."""
    badge_y = row.top + CAPTION_LINE / 2
    canvas.circle(MARGIN + BADGE_R, badge_y, BADGE_R, fill='#ffffff', stroke=EDGE)
    canvas.text(
        MARGIN + BADGE_R,
        badge_y,
        str(number),
        size=13.0,
        bold=True,
        fill=INK['plain'],
    )
    for index, line in enumerate(row.caption_lines):
        canvas.text(
            TEXT_X,
            row.top + CAPTION_LINE / 2 + index * CAPTION_LINE,
            line,
            size=CAPTION_SIZE,
            fill=INK['plain'],
            anchor='start',
        )
    note_top = row.top + len(row.caption_lines) * CAPTION_LINE + NOTE_GAP
    for index, line in enumerate(row.note_lines):
        canvas.text(
            TEXT_X,
            note_top + NOTE_LINE / 2 + index * NOTE_LINE,
            line,
            size=NOTE_SIZE,
            fill=MUTED,
            anchor='start',
        )
    row.step.view.draw(canvas, MARGIN + CAPTION_W + COLUMN_GAP, row.top)


def _draw_arrow(canvas: Canvas, row: _Row, following: _Row, transition: str) -> None:
    """Draw the arrow from one badge to the next, with its transition text."""
    x = MARGIN + BADGE_R
    start = row.top + CAPTION_LINE / 2 + BADGE_R + 3
    end = following.top + CAPTION_LINE / 2 - BADGE_R - 3
    canvas.line(x, start, x, end, stroke=EDGE, width=1.6, arrow=True)
    if transition:
        canvas.text(
            TEXT_X,
            row.top + row.height + ROW_GAP / 2,
            transition,
            size=NOTE_SIZE,
            fill=MUTED,
            anchor='start',
        )


def _legend_width(legend: Sequence[tuple[str, str]]) -> float:
    """The width of the legend row, with a swatch and a gap for each entry."""
    return sum(20.0 + text_width(label, LEGEND_SIZE) + 24.0 for _, label in legend)


def _draw_legend(canvas: Canvas, legend: Sequence[tuple[str, str]], top: float) -> None:
    """Draw one swatch and label for each (role, label) pair, in one row."""
    if not legend:
        return
    x = MARGIN
    middle = top + 8.0
    for role, label in legend:
        canvas.rect(x, middle - 7.0, 14.0, 14.0, fill=fill_for(role), stroke=EDGE)
        canvas.text(
            x + 20.0,
            middle,
            label,
            size=LEGEND_SIZE,
            fill=INK['plain'],
            anchor='start',
        )
        x += 20.0 + text_width(label, LEGEND_SIZE) + 24.0


__all__ = ['Step', 'Walk', 'wrap']
