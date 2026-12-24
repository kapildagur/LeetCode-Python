"""Colours and sizes shared by the data structure components.

Each role has one meaning in every figure. The fills are the categorical slots of
the data-viz reference palette, light steps for a light surface, and the dark steps
in DARK_OVERRIDES for a dark surface. Text on a fill is near-black, except on the
violet slot, which takes white. A role also has an outline, so the role reads
without colour.
"""

from __future__ import annotations

ROLES = ('plain', 'i', 'j', 'match', 'stored')

FILL = {
    'plain': '#ffffff',
    'i': '#eb6834',
    'j': '#2a78d6',
    'match': '#1baf7a',
    'stored': '#6250d6',
}
INK = {
    'plain': '#202124',
    'i': '#0b0b0b',
    'j': '#0b0b0b',
    'match': '#0b0b0b',
    'stored': '#ffffff',
}
POINTER = {'i': '#a8430f', 'j': '#1f63b4', 'match': '#137a52'}
ROLE_LABEL = {
    'plain': 'not in this step',
    'i': 'current element',
    'j': 'second element',
    'match': 'matching or finished',
    'stored': 'stored in this step',
}
# The outline of each role: its stroke width, and whether it is dashed. The second
# cue lets a reader tell the roles apart when the colour does not reach them.
OUTLINE = {
    'plain': (1.0, False),
    'i': (1.0, False),
    'j': (2.0, True),
    'match': (3.0, False),
    'stored': (1.0, False),
}
EDGE = '#5f6368'
MUTED = '#5f6368'
FOUND = '#137a52'
MAP_HEADER = '#e8eaed'
CURVE = '#b45f06'

# Dark theme. Each entry replaces one light colour on one kind of element when the
# reader's system asks for a dark scheme. The element and attribute are part of the
# key, because the same hex value is a fill in one place and ink in another.
DARK_SURFACE = '#1e1f22'
DARK_OVERRIDES: tuple[tuple[str, str, str, str], ...] = (
    ('rect', 'fill', '#ffffff', '#3c4043'),
    ('circle', 'fill', '#ffffff', '#3c4043'),
    ('rect', 'fill', '#eb6834', '#d95926'),
    ('circle', 'fill', '#eb6834', '#d95926'),
    ('rect', 'fill', '#2a78d6', '#3987e5'),
    ('circle', 'fill', '#2a78d6', '#3987e5'),
    ('rect', 'fill', '#1baf7a', '#199e70'),
    ('circle', 'fill', '#1baf7a', '#199e70'),
    ('rect', 'fill', '#6250d6', '#9085e9'),
    ('circle', 'fill', '#6250d6', '#9085e9'),
    ('rect', 'fill', MAP_HEADER, '#303134'),
    ('rect', 'stroke', EDGE, '#9aa0a6'),
    ('circle', 'stroke', EDGE, '#9aa0a6'),
    ('line', 'stroke', EDGE, '#9aa0a6'),
    ('path', 'stroke', EDGE, '#9aa0a6'),
    ('path', 'fill', EDGE, '#9aa0a6'),
    ('path', 'stroke', CURVE, '#e8a15c'),
    ('text', 'fill', INK['plain'], '#f1f3f4'),
    ('text', 'fill', MUTED, '#9aa0a6'),
    ('text', 'fill', POINTER['i'], '#f29d6b'),
    ('text', 'fill', POINTER['j'], '#8ab4f8'),
    ('text', 'fill', POINTER['match'], '#81c995'),
    ('line', 'stroke', FOUND, '#81c995'),
)

CELL = 52.0  # width of one cell
CELL_H = 44.0  # height of one cell
CELL_RADIUS = 8.0  # corner radius of every cell, box or table
POINTER_H = 30.0  # room above a cell for its pointer label
INDEX_H = 18.0  # room below a cell for its index
NODE_R = 20.0  # radius of a graph node, tree node or list node
LABEL_SIZE = 14.0
SMALL_SIZE = 10.0

__all__ = [
    'CELL',
    'CELL_H',
    'CELL_RADIUS',
    'CURVE',
    'DARK_OVERRIDES',
    'DARK_SURFACE',
    'EDGE',
    'FILL',
    'FOUND',
    'INDEX_H',
    'INK',
    'LABEL_SIZE',
    'MAP_HEADER',
    'MUTED',
    'NODE_R',
    'OUTLINE',
    'POINTER',
    'POINTER_H',
    'ROLES',
    'ROLE_LABEL',
    'SMALL_SIZE',
    'fill_for',
    'ink_for',
    'outline_for',
]


def fill_for(role: str) -> str:
    """The fill colour of a role. An unknown role is an error."""
    if role not in FILL:
        raise ValueError(f'unknown role {role!r}; expected one of {", ".join(ROLES)}')
    return FILL[role]


def ink_for(role: str) -> str:
    """The text colour that reads on the fill of a role."""
    if role not in INK:
        raise ValueError(f'unknown role {role!r}; expected one of {", ".join(ROLES)}')
    return INK[role]


def outline_for(role: str) -> tuple[float, bool]:
    """The stroke width and the dashed flag of a role. An unknown role is an error."""
    if role not in OUTLINE:
        raise ValueError(f'unknown role {role!r}; expected one of {", ".join(ROLES)}')
    return OUTLINE[role]
