"""Write a Graphviz walk figure from a trace file.

Each step is one row: a label box, the array with its pointers, and the optional
map. Arrows link the rows in order. The same trace file drives the interactive
component, so the figure and the widget cannot disagree.

Usage: python tools/figures/trace_to_dot.py [root]
Writes <stem>-walk.dot next to every <stem>.trace.json under root.
"""

from __future__ import annotations

import json
import sys
from html import escape as _html_escape
from pathlib import Path

# Categorical slots from the dataviz reference palette (light steps). One meaning
# per role in every figure. Text is near-black, except on the violet slot.


def escape(text: str) -> str:
    """Escape HTML, and the square brackets that close attribute lists in dot."""
    return _html_escape(text).replace('[', '&#91;').replace(']', '&#93;')


FILL = {
    'plain': ('#ffffff', '#202124'),
    'i': ('#eb6834', '#0b0b0b'),
    'j': ('#2a78d6', '#0b0b0b'),
    'match': ('#1baf7a', '#0b0b0b'),
    'stored': ('#6250d6', '#ffffff'),
}
POINTER_TEXT = {'i': '#a8430f', 'j': '#1f63b4', 'match': '#137a52'}
ROLE_LABEL = {
    'i': 'current index',
    'j': 'second index',
    'match': 'matching pair or found entry',
    'stored': 'entry stored in the map',
}
EDGE = '#5f6368'
FOUND_EDGE = '#137a52'

HEADER = (
    '  graph [label=<<B>{title}</B>>, labelloc=t, fontname="Helvetica", fontsize=16,\n'
    '         bgcolor="#ffffff", pad=0.4, nodesep=0.45, ranksep=0.8];\n'
    '  node [shape=plaintext, fontname="Helvetica", fontsize=12];\n'
    '  edge [fontname="Helvetica", fontsize=11, color="'
    + EDGE
    + '", fontcolor="#3c4043"];\n'
)


def array_html(cells: list[dict]) -> str:
    pointers, values, indexes = [], [], []
    for k, cell in enumerate(cells):
        role = cell.get('role', 'plain')
        pointer = cell.get('pointer')
        if pointer:
            colour = POINTER_TEXT.get(pointer, '#202124')
            pointers.append(
                f'<TD BORDER="0"><FONT COLOR="{colour}"><B>{escape(pointer)}</B>'
                '<BR/>&#9660;</FONT></TD>'
            )
        else:
            pointers.append('<TD BORDER="0"> </TD>')
        fill, text = FILL[role]
        values.append(
            f'<TD PORT="c{k}" BGCOLOR="{fill}" WIDTH="52" HEIGHT="44">'
            f'<FONT COLOR="{text}" POINT-SIZE="16">'
            f'<B>{escape(str(cell["value"]))}</B></FONT></TD>'
        )
        indexes.append(
            f'<TD BORDER="0"><FONT POINT-SIZE="10" COLOR="#5f6368">{k}</FONT></TD>'
        )
    return (
        '<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4">'
        f'<TR>{"".join(pointers)}</TR><TR>{"".join(values)}</TR><TR>{"".join(indexes)}</TR>'
        '</TABLE>'
    )


def label_html(lines: list[str]) -> str:
    head, *rest = lines
    body = ''.join(f'{escape(line)}<BR ALIGN="LEFT"/>' for line in rest)
    return (
        '<TABLE BORDER="1" COLOR="#dadce0" CELLBORDER="0" CELLSPACING="0" '
        'CELLPADDING="8" '
        'WIDTH="300" BGCOLOR="#f8f9fa">'
        f'<TR><TD ALIGN="LEFT" BALIGN="LEFT"><B>{escape(head)}</B><BR ALIGN="LEFT"/>'
        f'{body}</TD></TR></TABLE>'
    )


def map_html(header: str, entries: list[dict]) -> str:
    rows = [f'<TR><TD COLSPAN="2" BGCOLOR="#e8eaed"><B>{escape(header)}</B></TD></TR>']
    if not entries:
        rows.append('<TR><TD COLSPAN="2"><FONT COLOR="#5f6368">empty</FONT></TD></TR>')
    for entry in entries:
        role = entry.get('role', 'plain')
        fill, text = FILL[role]
        key, value = escape(str(entry['key'])), escape(str(entry['value']))
        rows.append(
            f'<TR><TD PORT="k{key}" BGCOLOR="{fill}">'
            f'<FONT COLOR="{text}">{key}</FONT></TD>'
            f'<TD BGCOLOR="{fill}"><FONT COLOR="{text}">{value}</FONT></TD></TR>'
        )
    return (
        '<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="6" '
        'COLOR="#5f6368">' + ''.join(rows) + '</TABLE>'
    )


def legend_html(items: list[dict]) -> str:
    rows = ''.join(
        f'<TR><TD BGCOLOR="{FILL[item["role"]][0]}" WIDTH="22" HEIGHT="18"></TD>'
        f'<TD ALIGN="LEFT"><FONT POINT-SIZE="11">'
        f'{escape(item["label"])}</FONT></TD></TR>'
        for item in items
    )
    return (
        '<TABLE BORDER="1" COLOR="#dadce0" CELLBORDER="0" CELLSPACING="4" '
        'CELLPADDING="3" '
        'BGCOLOR="#ffffff"><TR><TD COLSPAN="2" ALIGN="LEFT"><B><FONT POINT-SIZE="11">'
        f'Legend</FONT></B></TD></TR>{rows}</TABLE>'
    )


def legend_items(trace: dict) -> list[dict]:
    if 'legend' in trace:
        return trace['legend']
    used: set[str] = set()
    for step in trace['steps']:
        used.update(cell.get('role', 'plain') for cell in step['cells'])
        for entry in step.get('map', {}).get('entries', []):
            used.add(entry.get('role', 'plain'))
    return [{'role': r, 'label': ROLE_LABEL[r]} for r in ROLE_LABEL if r in used]


def walk_dot(trace: dict, name: str) -> str:
    """Return the Graphviz source for one trace."""
    lines = [f'digraph "{name}" {{', HEADER.format(title=escape(trace['title']))]
    steps = trace['steps']
    for k, step in enumerate(steps, start=1):
        label_lines = [step['caption']]
        if step.get('note'):
            label_lines.append(step['note'])
        has_map = 'map' in step
        names = [f'label{k}', f'arr{k}'] + ([f'map{k}'] if has_map else [])
        lines.append(f'  label{k} [label=<{label_html(label_lines)}>];')
        lines.append(f'  arr{k} [label=<{array_html(step["cells"])}>];')
        if has_map:
            lines.append(
                f'  map{k} [label=<'
                f'{map_html(step["map"]["header"], step["map"]["entries"])}>];'
            )
        lines.append(f'  {{rank=same; {"; ".join(names)};}}')
        lines.append(f'  {" -> ".join(names)} [style=invis];')
        if k > 1:
            lines.append(f'  label{k - 1} -> label{k} [style=invis, weight=100];')
            lines.append(
                f'  arr{k - 1} -> arr{k} [color="{EDGE}", penwidth=1.6, '
                'arrowsize=0.9, weight=100];'
            )
        if has_map:
            for index, cell in enumerate(step['cells']):
                if cell.get('role') != 'i':
                    continue
                for entry in step['map']['entries']:
                    if entry.get('role') == 'match':
                        key = escape(str(entry['key']))
                        lines.append(
                            f'  arr{k}:c{index} -> map{k}:k{key} [style=dashed, '
                            f'color="{FOUND_EDGE}", fontcolor="{FOUND_EDGE}", '
                            'labelfloat=true, '
                            'label="found in seen"];'
                        )
    lines.append(f'  legend [label=<{legend_html(legend_items(trace))}>];')
    lines.append('  {rank=sink; legend;}')
    lines.append('}')
    return '\n'.join(lines) + '\n'


def main(root: Path) -> int:
    written = 0
    for path in sorted(root.rglob('*.trace.json')):
        trace = json.loads(path.read_text(encoding='utf-8'))
        stem = path.name[: -len('.trace.json')]
        target = path.with_name(f'{stem}-walk.dot')
        target.write_text(walk_dot(trace, f'{stem}-walk'), encoding='utf-8')
        written += 1
    print(f'wrote {written} walk figure source(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else 'src')))
