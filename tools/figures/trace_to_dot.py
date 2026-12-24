"""Write a Graphviz walk figure from a trace file.

Each step is one row: a label box, the array with its pointers, and the optional
map. Arrows link the rows in order. The same trace file drives the interactive
component, so the figure and the widget cannot disagree.

Usage: python tools/figures/trace_to_dot.py [root]
Writes <stem>-walk.dot next to every <stem>.trace.json under root.
"""

from __future__ import annotations

import json
import re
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


def node_html(pointer: str, value: object, role: str) -> str:
    """A node of a linked list or a tree: a pointer label above a value box."""
    fill, text = FILL[role]
    colour = POINTER_TEXT.get(pointer, '#202124')
    pointer_cell = (
        f'<FONT COLOR="{colour}"><B>{escape(pointer)}</B></FONT>' if pointer else ' '
    )
    return (
        '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2">'
        f'<TR><TD>{pointer_cell}</TD></TR>'
        f'<TR><TD BORDER="1" BGCOLOR="{fill}" WIDTH="46" HEIGHT="36">'
        f'<FONT COLOR="{text}" POINT-SIZE="15"><B>{escape(str(value))}</B></FONT>'
        '</TD></TR></TABLE>'
    )


def list_row(k: int, step: dict, cycle_to, lines: list[str]) -> None:
    """Draw one linked list step: a chain of nodes that ends in null."""
    cells = step['cells']
    names = [f'n{k}_{i}' for i in range(len(cells))]
    for name, cell in zip(names, cells, strict=True):
        html = node_html(
            cell.get('pointer', ''), cell['value'], cell.get('role', 'plain')
        )
        lines.append(f'  {name} [shape=plaintext, label=<{html}>];')
    nil = f'nil{k}'
    lines.append(
        f'  {nil} [shape=plaintext, label=<<FONT POINT-SIZE="13">null</FONT>>];'
    )
    chain = names + [nil]
    lines.append(f'  {{rank=same; label{k}; {"; ".join(chain)};}}')
    for a, b in zip(chain, chain[1:], strict=False):
        lines.append(
            f'  {a} -> {b} [color="{EDGE}", penwidth=1.6, arrowsize=0.8, weight=10];'
        )
    if cycle_to is not None and names:
        lines.append(
            f'  {names[-1]} -> {names[cycle_to]} [constraint=false, style=dashed, '
            'color="#b45f06", arrowsize=0.8];'
        )
    lines.append(f'  label{k} -> {chain[0]} [style=invis];')


def tree_children(cells: list[dict]) -> dict[int, list[int | None]]:
    """Map each present cell to its (left, right) children, LeetCode's level-order rule.

    The next two entries after a node are its left and right children. A null
    entry takes its position and gives None, so a lone right child keeps its side.
    """
    children: dict[int, list[int | None]] = {}
    if not cells or str(cells[0]['value']) == 'null':
        return children
    queue = [0]
    index = 1
    while queue and index < len(cells):
        parent = queue.pop(0)
        slots: list[int | None] = []
        for _ in range(2):
            if index < len(cells) and str(cells[index]['value']) != 'null':
                slots.append(index)
                queue.append(index)
            else:
                slots.append(None)
            index += 1
        children[parent] = slots
    return children


def tree_row(k: int, step: dict, lines: list[str]) -> int:
    """Draw one binary tree step from its level-order cells. Returns its levels."""
    cells = step['cells']
    children = tree_children(cells)
    present = (
        sorted(
            {0} & set(children)
            | {c for kids in children.values() for c in kids if c is not None}
        )
        if children
        else []
    )
    for i in present:
        cell = cells[i]
        html = node_html(
            cell.get('pointer', ''), cell['value'], cell.get('role', 'plain')
        )
        lines.append(f'  t{k}_{i} [shape=plaintext, label=<{html}>];')
    for parent, slots in sorted(children.items()):
        for side, child in enumerate(slots):
            if child is not None:
                lines.append(
                    f'  t{k}_{parent} -> t{k}_{child} [color="{EDGE}", arrowsize=0.7];'
                )
            elif any(c is not None for c in slots):
                # An invisible placeholder keeps the other child on its own side.
                hidden = f'h{k}_{parent}_{side}'
                lines.append(f'  {hidden} [shape=point, style=invis, width=0.1];')
                lines.append(f'  t{k}_{parent} -> {hidden} [style=invis];')
    same = [f'label{k}']
    if present:
        same.append(f't{k}_0')
        lines.append(f'  label{k} -> t{k}_0 [style=invis];')
    lines.append(f'  {{rank=same; {"; ".join(same)};}}')
    levels = 0
    frontier = [0] if present else []
    while frontier:
        levels += 1
        frontier = [
            c for node in frontier for c in children.get(node, []) if c is not None
        ]
    return max(levels, 1)


def _value_box(cell: dict, width: int = 52, height: int = 44) -> str:
    """A bordered box holding one value, filled with the role colour."""
    fill, text = FILL[cell.get('role', 'plain')]
    value = escape(str(cell['value']))
    return (
        f'<TD BORDER="1" BGCOLOR="{fill}" WIDTH="{width}" HEIGHT="{height}">'
        f'<FONT COLOR="{text}" POINT-SIZE="16"><B>{value}</B></FONT></TD>'
    )


def stack_html(cells: list[dict]) -> str:
    """A stack: the last cell is the top, drawn first, so the top sits at the top."""
    table = '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2">'
    if not cells:
        return table + '<TR><TD><FONT COLOR="#5f6368">empty</FONT></TD></TR></TABLE>'
    rows = []
    last = len(cells) - 1
    for index in range(last, -1, -1):
        cell = cells[index]
        pointer = cell.get('pointer') or ('top' if index == last else '')
        colour = POINTER_TEXT.get(pointer, '#202124')
        label = (
            f'<FONT COLOR="{colour}"><B>{escape(pointer)}</B></FONT>'
            if pointer
            else ' '
        )
        rows.append(f'<TR><TD>{label}</TD>{_value_box(cell, 52, 36)}</TR>')
    return table + ''.join(rows) + '</TABLE>'


def set_html(cells: list[dict]) -> str:
    """A set: its items in braces, with no order and no indexes."""
    items = ''.join(_value_box(cell, 46, 36) for cell in cells)
    if not cells:
        items = '<TD><FONT COLOR="#5f6368">empty</FONT></TD>'
    return (
        '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="6" CELLPADDING="2"><TR>'
        '<TD><FONT POINT-SIZE="20"><B>{</B></FONT></TD>'
        f'{items}'
        '<TD><FONT POINT-SIZE="20"><B>}</B></FONT></TD>'
        '</TR></TABLE>'
    )


def matrix_html(cells: list[dict]) -> str:
    """A matrix, one line per row. Shorter rows are centred, as in a triangle.

    The grid has two half-width columns for each cell of the longest row. A row
    with L cells in a grid of N cells gets N - L half-width spacers on each side,
    so every row has the same number of columns and rows centre on one axis.
    """
    rows: dict[int, list[dict]] = {}
    for cell in cells:
        rows.setdefault(int(cell.get('row', 0)), []).append(cell)
    width = max(len(items) for items in rows.values())
    spacer = '<TD WIDTH="26" HEIGHT="44" BORDER="0"> </TD>'
    lines = ['<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="3" CELLPADDING="0">']
    for row in sorted(rows):
        items = rows[row]
        pad = width - len(items)
        boxes = ''.join(
            _value_box(c, 52, 44).replace('<TD ', '<TD COLSPAN="2" ', 1) for c in items
        )
        lines.append(f'<TR>{spacer * pad}{boxes}{spacer * pad}</TR>')
    lines.append('</TABLE>')
    return ''.join(lines)


def html_row(k: int, html: str, lines: list[str]) -> None:
    """Place one HTML node on the rank of its step label."""
    lines.append(f'  arr{k} [label=<{html}>];')
    lines.append(f'  {{rank=same; label{k}; arr{k};}}')
    lines.append(f'  label{k} -> arr{k} [style=invis];')


def graph_row(k: int, step: dict, lines: list[str]) -> None:
    """Draw one graph step: its nodes, with their roles, and its edges."""
    graph = step['graph']
    directed = graph.get('directed', False)

    def name(node_id: str) -> str:
        return f'g{k}_' + re.sub(r'\W', '_', str(node_id))

    nodes = graph['nodes']
    for node in nodes:
        fill, text = FILL[node.get('role', 'plain')]
        label = escape(str(node.get('label', node['id'])))
        lines.append(
            f'  {name(node["id"])} [shape=circle, style=filled, fillcolor="{fill}", '
            f'fontcolor="{text}", fontsize=14, label="{label}"];'
        )
    for edge in graph.get('edges', []):
        colour = FOUND_EDGE if edge.get('role') == 'match' else EDGE
        arrow = 'normal' if directed else 'none'
        lines.append(
            f'  {name(edge["from"])} -> {name(edge["to"])} [color="{colour}", '
            f'dir={arrow}, arrowsize=0.7];'
        )
    if nodes:
        lines.append(f'  {{rank=same; label{k}; {name(nodes[0]["id"])};}}')
        lines.append(f'  label{k} -> {name(nodes[0]["id"])} [style=invis];')


def _chain_edge(k: int, structure: str, levels: int) -> str:
    """Rank the label of step k below the label of step k - 1."""
    if structure == 'array':
        return f'  label{k - 1} -> label{k} [style=invis, weight=100];'
    return f'  label{k - 1} -> label{k} [style=invis, weight=100, minlen={levels}];'


def walk_dot(trace: dict, name: str) -> str:
    """Return the Graphviz source for one trace."""
    lines = [f'digraph "{name}" {{', HEADER.format(title=escape(trace['title']))]
    structure = trace.get('structure', 'array')
    previous_levels = 1
    for k, step in enumerate(trace['steps'], start=1):
        label_lines = [step['caption']]
        if step.get('note'):
            label_lines.append(step['note'])
        lines.append(f'  label{k} [label=<{label_html(label_lines)}>];')
        if structure == 'linked-list':
            list_row(k, step, step.get('cycle_to'), lines)
            levels = 1
        elif structure == 'tree':
            levels = tree_row(k, step, lines)
        elif structure == 'stack':
            html_row(k, stack_html(step['cells']), lines)
            levels = 1
        elif structure == 'set':
            html_row(k, set_html(step['cells']), lines)
            levels = 1
        elif structure == 'matrix':
            html_row(k, matrix_html(step['cells']), lines)
            levels = 1
        elif structure == 'graph':
            graph_row(k, step, lines)
            levels = 1
        else:
            levels = 1
            row_lines, found = array_row(k, step)
            lines.extend(row_lines)
        if k > 1:
            lines.append(_chain_edge(k, structure, previous_levels))
            if structure == 'array':
                lines.append(
                    f'  arr{k - 1} -> arr{k} [color="{EDGE}", penwidth=1.6, '
                    'arrowsize=0.9, weight=100];'
                )
        if structure == 'array':
            lines.extend(found)
        previous_levels = levels
    lines.append(f'  legend [label=<{legend_html(legend_items(trace))}>];')
    lines.append('  {rank=sink; legend;}')
    lines.append('}')
    return '\n'.join(lines) + '\n'


def array_row(k: int, step: dict) -> tuple[list[str], list[str]]:
    """Draw one array step, with its optional hash map, on the label's rank.

    Returns the edges that link cells to map entries. They are emitted after the
    rows are chained, so the order of the output stays fixed.
    """
    lines: list[str] = []
    has_map = 'map' in step
    names = [f'label{k}', f'arr{k}'] + ([f'map{k}'] if has_map else [])
    lines.append(f'  arr{k} [label=<{array_html(step["cells"])}>];')
    if has_map:
        header = step['map']['header']
        lines.append(f'  map{k} [label=<{map_html(header, step["map"]["entries"])}>];')
    lines.append(f'  {{rank=same; {"; ".join(names)};}}')
    lines.append(f'  {" -> ".join(names)} [style=invis];')
    found: list[str] = []
    if has_map:
        for index, cell in enumerate(step['cells']):
            if cell.get('role') != 'i':
                continue
            for entry in step['map']['entries']:
                if entry.get('role') != 'match':
                    continue
                key = escape(str(entry['key']))
                found.append(
                    f'  arr{k}:c{index} -> map{k}:k{key} [style=dashed, '
                    f'color="{FOUND_EDGE}", fontcolor="{FOUND_EDGE}", labelfloat=true, '
                    'label="found in seen"];'
                )
    return lines, found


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
