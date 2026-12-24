"""Build a Walk from a trace, the JSON that the figure tools already read.

A trace names its structure with 'structure' (array by default) and holds a list of
steps. Each step has a caption, an optional note and transition, and the data of its
structure: 'cells' for the list-like structures, 'graph' for a graph, 'words' and an
optional 'path' for a trie, and an optional 'map' table. The format is version 1 of
the trace schema.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from .style import ROLE_LABEL
from .views import (
    ArrayView,
    Edge,
    GraphView,
    HeapView,
    Item,
    LinkedListView,
    MapView,
    MatrixView,
    QueueView,
    Row,
    SetView,
    StackView,
    TreeView,
    TrieView,
    View,
)
from .walk import Step, Walk

__all__ = ['STRUCTURES', 'walk_from_trace']

STRUCTURES = (
    'array',
    'linked-list',
    'tree',
    'stack',
    'queue',
    'heap',
    'set',
    'matrix',
    'graph',
    'trie',
)
NULL_VALUE = 'null'


def walk_from_trace(trace: Mapping[str, object]) -> Walk:
    """Return the Walk for a trace. A malformed trace raises ValueError or KeyError.

    The error names the step, the key or the structure that is wrong.
    """
    structure = str(trace.get('structure', 'array'))
    if structure not in STRUCTURES:
        raise ValueError(
            f'unknown structure {structure!r}; expected one of {", ".join(STRUCTURES)}'
        )
    raw_steps = trace.get('steps')
    if not isinstance(raw_steps, list) or not raw_steps:
        raise ValueError("a trace needs a non-empty 'steps' list")
    steps = [
        _step(structure, raw, number) for number, raw in enumerate(raw_steps, start=1)
    ]
    legend = _legend(trace, raw_steps)
    return Walk(
        title=str(_require(trace, 'title', 'the trace')), steps=steps, legend=legend
    )


def _require(mapping: Mapping[str, object], key: str, where: str) -> object:
    """Return mapping[key], or raise ValueError that names the key and the step."""
    if key not in mapping:
        raise ValueError(f'{where} has no {key!r}')
    return mapping[key]


def _step(structure: str, raw: object, number: int) -> Step:
    """Build one step. The view is the structure, with its map beside it if any."""
    where = f'step {number}'
    if not isinstance(raw, Mapping):
        raise ValueError(f'{where} is not an object')
    caption = str(_require(raw, 'caption', where))
    view = _view(structure, raw, where)
    if 'map' in raw:
        view = Row([view, _map(raw['map'], where)])
    return Step(
        caption=caption,
        view=view,
        note=str(raw.get('note', '')),
        transition=str(raw.get('transition', '')),
    )


def _item(cell: Mapping[str, object]) -> Item:
    return Item(
        value=cell['value'],
        role=str(cell.get('role', 'plain')),
        pointer=str(cell.get('pointer', '')),
    )


def _cells(raw: Mapping[str, object], where: str) -> list[Mapping[str, object]]:
    cells = _require(raw, 'cells', where)
    if not isinstance(cells, list):
        raise ValueError(f"{where} has 'cells' that is not a list")
    return cells


def _view(structure: str, raw: Mapping[str, object], where: str) -> View:
    if structure == 'graph':
        return _graph(_require(raw, 'graph', where), where)
    if structure == 'trie':
        return _trie(raw, where)
    cells = _cells(raw, where)
    if structure == 'array':
        return ArrayView([_item(cell) for cell in cells])
    if structure == 'queue':
        return QueueView([_item(cell) for cell in cells])
    if structure == 'heap':
        return HeapView([_item(cell) for cell in cells])
    if structure == 'stack':
        return StackView([_item(cell) for cell in cells])
    if structure == 'set':
        return SetView([_item(cell) for cell in cells])
    if structure == 'linked-list':
        cycle_to = raw.get('cycle_to')
        return LinkedListView(
            [_item(cell) for cell in cells],
            cycle_to=None if cycle_to is None else int(cycle_to),
        )
    if structure == 'tree':
        levels: list[Item | None] = [
            None if str(cell['value']) == NULL_VALUE else _item(cell) for cell in cells
        ]
        return TreeView(levels)
    return MatrixView(_rows(cells))


def _trie(raw: Mapping[str, object], where: str) -> TrieView:
    words = _require(raw, 'words', where)
    if not isinstance(words, list):
        raise ValueError(f"{where} has 'words' that is not a list")
    return TrieView(words=[str(word) for word in words], path=str(raw.get('path', '')))


def _rows(cells: Sequence[Mapping[str, object]]) -> list[list[Item]]:
    """Group matrix cells by their 'row' number, keeping the order within a row."""
    grouped: dict[int, list[Item]] = {}
    for cell in cells:
        grouped.setdefault(int(cell.get('row', 0)), []).append(_item(cell))
    return [grouped[row] for row in sorted(grouped)]


def _graph(graph: object, where: str) -> GraphView:
    if not isinstance(graph, Mapping):
        raise ValueError(f"{where} has a 'graph' that is not an object")
    raw_nodes = _require(graph, 'nodes', where)
    raw_edges = graph.get('edges', [])
    if not isinstance(raw_nodes, list) or not isinstance(raw_edges, list):
        raise ValueError(
            f"{where} has a 'graph' whose 'nodes' or 'edges' is not a list"
        )
    nodes: dict[str, Item] = {}
    for node in raw_nodes:
        node_id = str(node['id'])
        nodes[node_id] = Item(
            value=node.get('label', node_id),
            role=str(node.get('role', 'plain')),
        )
    edges = [
        Edge(
            source=str(edge['from']),
            target=str(edge['to']),
            role=str(edge.get('role', 'plain')),
        )
        for edge in raw_edges
    ]
    directed = bool(graph.get('directed', False))
    return GraphView(nodes=nodes, edges=edges, directed=directed)


def _map(raw: object, where: str) -> MapView:
    if not isinstance(raw, Mapping):
        raise ValueError(f"{where} has a 'map' that is not an object")
    entries = [
        (entry['key'], entry['value'], str(entry.get('role', 'plain')))
        for entry in raw.get('entries', [])
    ]
    return MapView(header=str(_require(raw, 'header', where)), entries=entries)


def _legend(
    trace: Mapping[str, object], raw_steps: Sequence[object]
) -> list[tuple[str, str]]:
    """The legend the trace gives, or one entry for each role that the steps use."""
    if 'legend' in trace:
        return [(str(entry['role']), str(entry['label'])) for entry in trace['legend']]
    used: set[str] = set()
    for raw in raw_steps:
        if not isinstance(raw, Mapping):
            continue
        if raw.get('path'):
            used.add('match')  # the nodes that spell a trie path are in this role
        for cell in raw.get('cells', []):
            used.add(str(cell.get('role', 'plain')))
        graph = raw.get('graph', {})
        for node in graph.get('nodes', []) if isinstance(graph, Mapping) else []:
            used.add(str(node.get('role', 'plain')))
    return [(role, ROLE_LABEL[role]) for role in ROLE_LABEL if role in used]
