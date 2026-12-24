"""Reusable views of data structures. Each view draws itself onto a canvas.

A view is built from plain data: a list of Items for arrays, stacks, sets and linked
lists; a LeetCode level-order list for trees; nodes and edges for graphs; rows for
matrices; and keyed entries for maps. Each view reports its size with size() and
draws itself with draw(canvas, x, y). draw() returns anchor points, so a walk can
connect one step to the next. Every view has the anchors 'top' and 'bottom'. The
other anchor names are described on each class.
"""

from __future__ import annotations

import math
from collections import deque
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Protocol

from .style import (
    CELL,
    CELL_H,
    CELL_RADIUS,
    EDGE,
    FOUND,
    INDEX_H,
    INK,
    LABEL_SIZE,
    MAP_HEADER,
    MUTED,
    NODE_R,
    POINTER,
    POINTER_H,
    SMALL_SIZE,
    fill_for,
    ink_for,
    outline_for,
)
from .svg import Canvas

Point = tuple[float, float]
Anchors = dict[str, Point]

__all__ = [
    'Anchors',
    'ArrayView',
    'Edge',
    'GraphView',
    'HeapView',
    'Item',
    'LinkedListView',
    'MapView',
    'MatrixView',
    'Point',
    'QueueView',
    'Row',
    'SetView',
    'StackView',
    'TreeView',
    'TrieView',
    'View',
]


@dataclass(frozen=True, slots=True)
class Item:
    """One value in a structure: what it holds, its role, and an optional pointer.

    The pointer is a label such as 'i' or 'slow' drawn beside the value.
    """

    value: object
    role: str = 'plain'
    pointer: str = ''

    def __post_init__(self) -> None:
        fill_for(self.role)  # raises ValueError for an unknown role


class View(Protocol):
    """Anything that can be measured and drawn."""

    def size(self) -> tuple[float, float]:
        """The width and height the view needs."""
        ...

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        """Draw the view with its top-left corner at (x, y) and return its anchors."""
        ...


def _box(
    canvas: Canvas,
    x: float,
    y: float,
    item: Item,
    width: float,
    height: float,
    *,
    radius: float = CELL_RADIUS,
) -> Point:
    """Draw one value box with its value. Returns the centre of the box."""
    stroke_width, dashed = outline_for(item.role)
    canvas.rect(
        x,
        y,
        width,
        height,
        fill=fill_for(item.role),
        radius=radius,
        stroke_width=stroke_width,
        dashed=dashed,
    )
    cx, cy = x + width / 2, y + height / 2
    canvas.text(
        cx,
        cy,
        str(item.value),
        size=LABEL_SIZE + 2,
        fill=ink_for(item.role),
        bold=True,
    )
    return cx, cy


def _pointer(canvas: Canvas, cx: float, cy: float, item: Item) -> None:
    """Draw the pointer label of an item, centred on (cx, cy), if it has one."""
    if item.pointer:
        colour = POINTER.get(item.role, INK['plain'])
        canvas.text(cx, cy, item.pointer, size=LABEL_SIZE, fill=colour, bold=True)


def _side_pointer(canvas: Canvas, box_right: float, cy: float, item: Item) -> None:
    """Draw the pointer label of a node to the right of its box.

    A label above a node would sit on the edge that enters the node from its parent.
    """
    if item.pointer:
        colour = POINTER.get(item.role, INK['plain'])
        canvas.text(
            box_right + 6,
            cy,
            item.pointer,
            size=LABEL_SIZE,
            fill=colour,
            bold=True,
            anchor='start',
        )


def _node(canvas: Canvas, cx: float, cy: float, item: Item) -> None:
    """Draw one tree node as a circle with its value, as tree nodes are drawn."""
    stroke_width, dashed = outline_for(item.role)
    canvas.circle(
        cx,
        cy,
        NODE_R,
        fill=fill_for(item.role),
        stroke_width=stroke_width,
        dashed=dashed,
    )
    canvas.text(
        cx,
        cy,
        str(item.value),
        size=LABEL_SIZE,
        fill=ink_for(item.role),
        bold=True,
    )


@dataclass(frozen=True, slots=True)
class ArrayView:
    """A row of cells, read by index.

    index_row shows the index under each cell. Anchors: 'item{i}' at the centre of
    cell i, 'item{i}.top' and 'item{i}.bottom' at its edges.
    """

    items: Sequence[Item]
    index_row: bool = True

    def size(self) -> tuple[float, float]:
        width = max(len(self.items), 1) * CELL
        index = INDEX_H if self.index_row else 0.0
        return width, POINTER_H + CELL_H + index

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        if not self.items:
            canvas.text(x + width / 2, y + POINTER_H + CELL_H / 2, 'empty', fill=MUTED)
            return anchors
        top = y + POINTER_H
        for i, item in enumerate(self.items):
            left = x + i * CELL
            cx = left + CELL / 2
            _pointer(canvas, cx, y + POINTER_H / 2, item)
            _box(canvas, left, top, item, CELL, CELL_H)
            if self.index_row:
                canvas.text(
                    cx,
                    top + CELL_H + INDEX_H / 2,
                    str(i),
                    size=SMALL_SIZE,
                    fill=MUTED,
                )
            anchors[f'item{i}'] = (cx, top + CELL_H / 2)
            anchors[f'item{i}.top'] = (cx, top)
            anchors[f'item{i}.bottom'] = (cx, top + CELL_H)
        return anchors


@dataclass(frozen=True, slots=True)
class StackView:
    """A stack drawn upwards. The last item is the top, and it is drawn at the top.

    The bottom item is at index 0. Anchors: 'item{i}' at the centre of item i.
    """

    items: Sequence[Item]
    row_h: float = 36.0
    label_w: float = 44.0

    def size(self) -> tuple[float, float]:
        rows = max(len(self.items), 1)
        return self.label_w + CELL, rows * self.row_h

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        if not self.items:
            canvas.text(x + width / 2, y + self.row_h / 2, 'empty', fill=MUTED)
            return anchors
        last = len(self.items) - 1
        for row, index in enumerate(range(last, -1, -1)):
            item = self.items[index]
            top = y + row * self.row_h
            name = item.pointer or ('top' if index == last else '')
            if name:
                colour = POINTER.get(item.role, INK['plain'])
                canvas.text(
                    x + self.label_w / 2,
                    top + self.row_h / 2,
                    name,
                    size=LABEL_SIZE,
                    fill=colour,
                    bold=True,
                )
            anchors[f'item{index}'] = _box(
                canvas, x + self.label_w, top + 2, item, CELL, self.row_h - 4
            )
        return anchors


@dataclass(frozen=True, slots=True)
class SetView:
    """A set: its items in braces, with no order and no indexes.

    Anchors: 'item{i}' for the items in the order given.
    """

    items: Sequence[Item]
    box: float = 46.0
    gap: float = 6.0

    def size(self) -> tuple[float, float]:
        count = len(self.items)
        inner = count * self.box + max(count - 1, 0) * self.gap if count else 60.0
        return inner + 40.0, CELL_H

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        canvas.text(x + 10, y + height / 2, '{', size=24, bold=True)
        canvas.text(x + width - 10, y + height / 2, '}', size=24, bold=True)
        if not self.items:
            canvas.text(x + width / 2, y + height / 2, 'empty', fill=MUTED)
            return anchors
        left = x + 20
        for i, item in enumerate(self.items):
            anchors[f'item{i}'] = _box(
                canvas,
                left,
                y + (height - 36) / 2,
                item,
                self.box,
                36,
                radius=8,
            )
            left += self.box + self.gap
        return anchors


@dataclass(frozen=True, slots=True)
class MatrixView:
    """Rows of cells. A shorter row is centred under the widest row.

    Anchors: 'item{r}_{c}' for the cell in row r and column c.
    """

    rows: Sequence[Sequence[Item]]
    row_gap: float = 3.0

    def _widest(self) -> int:
        return max((len(row) for row in self.rows), default=0)

    def size(self) -> tuple[float, float]:
        count = len(self.rows)
        width = max(self._widest(), 1) * CELL
        height = count * CELL_H + max(count - 1, 0) * self.row_gap
        return width, max(height, CELL_H)

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        widest = self._widest()
        for r, row in enumerate(self.rows):
            offset = x + (widest - len(row)) * CELL / 2
            top = y + r * (CELL_H + self.row_gap)
            for c, item in enumerate(row):
                anchors[f'item{r}_{c}'] = _box(
                    canvas, offset + c * CELL, top, item, CELL, CELL_H
                )
        return anchors


@dataclass(frozen=True, slots=True)
class LinkedListView:
    """Circular nodes joined by arrows, ending in null.

    cycle_to is the index of the node that the last node points back to. The back
    pointer is drawn as a dashed arc under the nodes. Anchors: 'item{i}' at the
    centre of node i, and 'item{i}.top' at its top edge.
    """

    items: Sequence[Item]
    cycle_to: int | None = None
    link: float = 26.0
    null_w: float = 44.0

    def __post_init__(self) -> None:
        if self.cycle_to is not None and not 0 <= self.cycle_to < len(self.items):
            raise ValueError(
                f'cycle_to {self.cycle_to} is outside the {len(self.items)} nodes'
            )

    def size(self) -> tuple[float, float]:
        count = len(self.items)
        width = count * CELL + max(count - 1, 0) * self.link + self.link + self.null_w
        arc = 40.0 if self.cycle_to is not None else 0.0
        return width, POINTER_H + CELL_H + arc

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        top = y + POINTER_H
        centre_y = top + CELL_H / 2
        centres: list[Point] = []
        for i, item in enumerate(self.items):
            left = x + i * (CELL + self.link)
            cx = left + CELL / 2
            _pointer(canvas, cx, y + POINTER_H / 2, item)
            _node(canvas, cx, centre_y, item)
            centres.append((cx, centre_y))
            anchors[f'item{i}'] = (cx, centre_y)
            anchors[f'item{i}.top'] = (cx, centre_y - NODE_R)
        for (x1, y1), (x2, _) in zip(centres, centres[1:], strict=False):
            canvas.line(x1 + NODE_R, y1, x2 - NODE_R, y1, arrow=True)
        if not self.items:
            return anchors
        last_x, last_y = centres[-1]
        null_x = last_x + CELL / 2 + self.link
        canvas.line(last_x + NODE_R, last_y, null_x - 2, last_y, arrow=True)
        canvas.text(null_x + self.null_w / 2 - 6, last_y, 'null', size=13, fill=MUTED)
        if self.cycle_to is not None:
            # The arc runs under the nodes, so it never crosses a pointer label.
            bottom = last_y + NODE_R + 2
            end_x = centres[self.cycle_to][0]
            canvas.curve(last_x, bottom, end_x, bottom, bend=-40.0)
        return anchors


def _child_slots(
    levels: Sequence[Item | None],
) -> dict[int, tuple[int | None, int | None]]:
    """Map each reachable position to its (left, right) children.

    This is LeetCode's level-order rule: the two entries after a present node are its
    left and right children, and a None entry takes its position. A lone right child
    keeps its side.
    """
    slots: dict[int, tuple[int | None, int | None]] = {}
    if not levels or levels[0] is None:
        return slots
    queue: deque[int] = deque([0])
    index = 1
    while queue and index < len(levels):
        parent = queue.popleft()
        pair: list[int | None] = []
        for _ in range(2):
            if index < len(levels) and levels[index] is not None:
                pair.append(index)
                queue.append(index)
            else:
                pair.append(None)
            index += 1
        slots[parent] = (pair[0], pair[1])
    return slots


@dataclass(frozen=True, slots=True)
class TreeView:
    """A binary tree, given in LeetCode's level-order form.

    None marks a missing child. Nodes are placed in order, so a left subtree is drawn
    to the left of its root, and each level sits on its own row. Anchors: 'item{i}' for
    the position i in levels.
    """

    levels: Sequence[Item | None]
    x_gap: float = 60.0
    y_gap: float = 72.0

    def _layout(self) -> tuple[dict[int, int], dict[int, int]]:
        """Return the column and the depth of each reachable position."""
        if not self.levels or self.levels[0] is None:
            return {}, {}
        slots = _child_slots(self.levels)
        order: list[int] = []
        stack: list[tuple[int, bool]] = [(0, False)]
        while stack:
            node, expanded = stack.pop()
            if expanded:
                order.append(node)
                continue
            left, right = slots.get(node, (None, None))
            if right is not None:
                stack.append((right, False))
            stack.append((node, True))
            if left is not None:
                stack.append((left, False))
        column = {node: index for index, node in enumerate(order)}
        depth = {0: 0}
        queue: deque[int] = deque([0])
        while queue:
            node = queue.popleft()
            for child in slots.get(node, (None, None)):
                if child is not None:
                    depth[child] = depth[node] + 1
                    queue.append(child)
        return column, depth

    def size(self) -> tuple[float, float]:
        column, depth = self._layout()
        width = max(len(column) - 1, 0) * self.x_gap + CELL + 40.0
        levels_count = max(depth.values()) + 1 if depth else 1
        return width, POINTER_H + levels_count * self.y_gap

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        if not self.levels or self.levels[0] is None:
            canvas.text(x + width / 2, y + POINTER_H, 'empty', fill=MUTED)
            return anchors
        column, depth = self._layout()
        slots = _child_slots(self.levels)

        def centre(position: int) -> Point:
            cx = x + 20.0 + CELL / 2 + column[position] * self.x_gap
            cy = y + POINTER_H + depth[position] * self.y_gap + CELL_H / 2
            return cx, cy

        for parent, pair in slots.items():
            px, py = centre(parent)
            for child in pair:
                if child is not None:
                    kx, ky = centre(child)
                    canvas.line(px, py + NODE_R, kx, ky - NODE_R, width=1.2)
        for position in column:
            item = self.levels[position]
            if item is None:
                continue
            cx, cy = centre(position)
            _side_pointer(canvas, cx + NODE_R, cy, item)
            _node(canvas, cx, cy, item)
            anchors[f'item{position}'] = (cx, cy)
        return anchors


@dataclass(frozen=True, slots=True)
class Edge:
    """A line between two node ids. The role 'match' draws it in the found colour."""

    source: str
    target: str
    role: str = 'plain'

    def __post_init__(self) -> None:
        fill_for(self.role)  # raises ValueError for an unknown role
        if self.source == self.target:
            raise ValueError(f'self-loop on {self.source!r} is not drawn')


@dataclass(frozen=True, slots=True)
class GraphView:
    """Nodes and edges. Without positions, the nodes sit on a circle.

    nodes maps an id to its Item, and the item's value is the label shown. Every
    edge endpoint must be a key of nodes. Anchors: 'item{id}' at each node centre.
    """

    nodes: Mapping[str, Item]
    edges: Sequence[Edge] = ()
    directed: bool = False
    positions: Mapping[str, Point] | None = None

    def __post_init__(self) -> None:
        for edge in self.edges:
            for node in (edge.source, edge.target):
                if node not in self.nodes:
                    raise ValueError(f'edge refers to unknown node {node!r}')

    def _points(self) -> dict[str, Point]:
        if self.positions is not None:
            return {
                node: (float(px), float(py))
                for node, (px, py) in self.positions.items()
                if node in self.nodes
            }
        count = len(self.nodes)
        radius = max(70.0, 26.0 * count)
        centre = radius + NODE_R + 20.0
        points: dict[str, Point] = {}
        for index, node in enumerate(self.nodes):
            angle = 2 * math.pi * index / max(count, 1) - math.pi / 2
            points[node] = (
                centre + radius * math.cos(angle),
                centre + radius * math.sin(angle),
            )
        return points

    def size(self) -> tuple[float, float]:
        points = self._points()
        if not points:
            return 80.0, 80.0
        xs = [px for px, _ in points.values()]
        ys = [py for _, py in points.values()]
        return max(xs) + NODE_R + 20.0, max(ys) + NODE_R + 20.0

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        points = self._points()
        for edge in self.edges:
            ax, ay = points[edge.source]
            bx, by = points[edge.target]
            length = math.hypot(bx - ax, by - ay)
            ux, uy = (bx - ax) / length, (by - ay) / length
            matched = edge.role == 'match'
            canvas.line(
                x + ax + ux * NODE_R,
                y + ay + uy * NODE_R,
                x + bx - ux * NODE_R,
                y + by - uy * NODE_R,
                stroke=FOUND if matched else EDGE,
                width=2.2 if matched else 1.4,
                arrow=self.directed,
            )
        for node, item in self.nodes.items():
            if node not in points:
                continue
            px, py = points[node]
            stroke_width, dashed = outline_for(item.role)
            canvas.circle(
                x + px,
                y + py,
                NODE_R,
                fill=fill_for(item.role),
                stroke_width=stroke_width,
                dashed=dashed,
            )
            canvas.text(
                x + px,
                y + py,
                str(item.value),
                size=LABEL_SIZE,
                fill=ink_for(item.role),
                bold=True,
            )
            anchors[f'item{node}'] = (x + px, y + py)
        return anchors


@dataclass(frozen=True, slots=True)
class MapView:
    """A key to value table with a header. Anchors: 'entry{i}' at the value edge."""

    header: str
    entries: Sequence[tuple[object, object, str]]
    key_w: float = 90.0
    value_w: float = 90.0
    row_h: float = 30.0

    def size(self) -> tuple[float, float]:
        rows = 1 + max(len(self.entries), 1)
        return self.key_w + self.value_w, rows * self.row_h

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        canvas.rect(x, y, width, self.row_h, fill=MAP_HEADER)
        canvas.text(x + width / 2, y + self.row_h / 2, self.header, size=13, bold=True)
        if not self.entries:
            canvas.text(x + width / 2, y + self.row_h * 1.5, 'empty', fill=MUTED)
            return anchors
        for index, (key, value, role) in enumerate(self.entries):
            top = y + self.row_h * (index + 1)
            canvas.rect(x, top, self.key_w, self.row_h, fill=fill_for(role))
            canvas.rect(
                x + self.key_w, top, self.value_w, self.row_h, fill=fill_for(role)
            )
            canvas.text(
                x + self.key_w / 2,
                top + self.row_h / 2,
                str(key),
                size=15,
                fill=ink_for(role),
                bold=True,
            )
            canvas.text(
                x + self.key_w + self.value_w / 2,
                top + self.row_h / 2,
                str(value),
                size=15,
                fill=ink_for(role),
                bold=True,
            )
            anchors[f'entry{index}'] = (x + self.key_w, top + self.row_h / 2)
        return anchors


QUEUE_MIN_W = 300.0  # a queue is never narrower than this
QUEUE_ARROW = 56.0  # length of the dequeue and enqueue arrows
QUEUE_BAND = 40.0  # room under the cells for the arrows and their labels
HEAP_LEVEL_H = 72.0  # height of one level of a heap's tree
HEAP_SLOT_W = 60.0  # room for one node on the bottom level of a heap's tree
HEAP_GAP = 28.0  # room between a heap's tree and its array
TRIE_MARGIN = 40.0  # room around a trie for the root and the end rings


@dataclass(frozen=True, slots=True)
class QueueView:
    """A queue, read from the front (left) to the back (right). Items are not indexed.

    Arrows at the two ends show the operations: dequeue takes an item from the front,
    and enqueue adds one at the back. The first item is labelled 'front' and the last
    'back', unless the item has its own pointer. Anchors: 'item{i}' at the centre of
    item i, and 'top' and 'bottom'.
    """

    items: Sequence[Item]

    def size(self) -> tuple[float, float]:
        width = max(len(self.items) * CELL + 2 * QUEUE_ARROW, QUEUE_MIN_W)
        return width, POINTER_H + CELL_H + QUEUE_BAND

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        count = len(self.items)
        left = x + (width - count * CELL) / 2
        right = left + count * CELL
        top = y + POINTER_H
        arrow_y = top + CELL_H + 16.0
        if not count:
            canvas.text(x + width / 2, top + CELL_H / 2, 'empty', fill=MUTED)
        for i, item in enumerate(self.items):
            cell_left = left + i * CELL
            default = 'front' if i == 0 else ('back' if i == count - 1 else '')
            name = item.pointer or default
            if name:
                colour = POINTER.get(item.role, INK['plain'])
                canvas.text(
                    cell_left + CELL / 2,
                    y + POINTER_H / 2,
                    name,
                    size=LABEL_SIZE,
                    fill=colour,
                    bold=True,
                )
            anchors[f'item{i}'] = _box(canvas, cell_left, top, item, CELL, CELL_H)
        canvas.line(left - 4, arrow_y, left - QUEUE_ARROW, arrow_y, arrow=True)
        canvas.text(
            left - QUEUE_ARROW / 2, arrow_y + 16, 'dequeue', size=12, fill=MUTED
        )
        canvas.line(right + QUEUE_ARROW, arrow_y, right + 4, arrow_y, arrow=True)
        canvas.text(
            right + QUEUE_ARROW / 2, arrow_y + 16, 'enqueue', size=12, fill=MUTED
        )
        return anchors


@dataclass(frozen=True, slots=True)
class HeapView:
    """A binary heap: its tree, with the array that stores it under the tree.

    The item at position i has its children at 2i + 1 and 2i + 2, so each level of the
    tree is one row. The array shows the same items by position. Anchors: 'item{i}'
    for the tree node at position i, 'cell{i}' for the array cell, and 'top' and
    'bottom'.
    """

    items: Sequence[Item]

    def _levels(self) -> int:
        return max(len(self.items).bit_length(), 1)

    def _tree_width(self) -> float:
        return max(2 ** (self._levels() - 1) * HEAP_SLOT_W, CELL + 40.0)

    def _tree_height(self) -> float:
        return (self._levels() - 1) * HEAP_LEVEL_H + CELL_H

    def size(self) -> tuple[float, float]:
        width = max(self._tree_width(), max(len(self.items), 1) * CELL)
        height = self._tree_height() + HEAP_GAP + CELL_H + INDEX_H
        return width, height

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        if not self.items:
            canvas.text(x + width / 2, y + CELL_H / 2, 'empty', fill=MUTED)
            return anchors
        tree_width = self._tree_width()
        tree_left = x + (width - tree_width) / 2
        centres: list[Point] = []
        for position in range(len(self.items)):
            depth = (position + 1).bit_length() - 1
            slot = tree_width / 2**depth
            column = position + 1 - 2**depth
            cx = tree_left + (column + 0.5) * slot
            top = y + depth * HEAP_LEVEL_H
            centres.append((cx, top + CELL_H / 2))
        for parent, (px, py) in enumerate(centres):
            for child in (2 * parent + 1, 2 * parent + 2):
                if child < len(centres):
                    kx, ky = centres[child]
                    canvas.line(px, py + NODE_R, kx, ky - NODE_R, width=1.2)
        for position, (item, (cx, cy)) in enumerate(
            zip(self.items, centres, strict=True)
        ):
            _side_pointer(canvas, cx + NODE_R, cy, item)
            _node(canvas, cx, cy, item)
            anchors[f'item{position}'] = (cx, cy)
        array_left = x + (width - len(self.items) * CELL) / 2
        array_top = y + self._tree_height() + HEAP_GAP
        for position, item in enumerate(self.items):
            cell_left = array_left + position * CELL
            anchors[f'cell{position}'] = _box(
                canvas, cell_left, array_top, item, CELL, CELL_H
            )
            canvas.text(
                cell_left + CELL / 2,
                array_top + CELL_H + INDEX_H / 2,
                str(position),
                size=SMALL_SIZE,
                fill=MUTED,
            )
        return anchors


def _trie_children(words: Sequence[str]) -> dict[str, list[str]]:
    """Map each prefix to its child prefixes, in the order the words introduce them."""
    children: dict[str, list[str]] = {'': []}
    for word in words:
        for end in range(1, len(word) + 1):
            prefix = word[:end]
            if prefix not in children:
                children[prefix] = []
                children[word[: end - 1]].append(prefix)
    return children


def _trie_columns(children: Mapping[str, list[str]]) -> tuple[dict[str, float], int]:
    """Return the column of each prefix and the number of leaves.

    Leaves take the next column from left to right. A parent sits over the middle of
    its children.
    """
    order: list[str] = []
    stack = ['']
    while stack:
        node = stack.pop()
        order.append(node)
        stack.extend(reversed(children[node]))
    column: dict[str, float] = {}
    leaves = 0
    for node in order:
        if not children[node]:
            column[node] = float(leaves)
            leaves += 1
    # Children come after their parent in `order`, so walking it backwards
    # finishes every child before its parent.
    for node in reversed(order):
        if children[node]:
            column[node] = sum(column[kid] for kid in children[node]) / len(
                children[node]
            )
    return column, leaves


@dataclass(frozen=True, slots=True)
class TrieView:
    """A trie of words. Each node is one prefix, and a ring marks the end of a word.

    The nodes that spell path are drawn in the match role, so a walk can show a lookup.
    Anchors: 'node{prefix}' for each node, and 'node' for the root. Also 'top' and
    'bottom'.
    """

    words: Sequence[str]
    path: str = ''
    column_gap: float = 60.0  # room for two end rings side by side
    row_gap: float = 62.0

    def __post_init__(self) -> None:
        if any(not word for word in self.words):
            raise ValueError('an empty word has no node of its own')

    def _shape(self) -> tuple[dict[str, float], int]:
        return _trie_columns(_trie_children(self.words))

    def size(self) -> tuple[float, float]:
        _, leaves = self._shape()
        longest = max((len(word) for word in self.words), default=0)
        width = 2 * TRIE_MARGIN + max(leaves - 1, 0) * self.column_gap
        return width, 2 * TRIE_MARGIN + longest * self.row_gap

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        children = _trie_children(self.words)
        column, _ = self._shape()
        centres = {
            prefix: (
                x + TRIE_MARGIN + column[prefix] * self.column_gap,
                y + TRIE_MARGIN + len(prefix) * self.row_gap,
            )
            for prefix in children
        }
        for parent, kids in children.items():
            px, py = centres[parent]
            for kid in kids:
                kx, ky = centres[kid]
                canvas.line(px, py + NODE_R, kx, ky - NODE_R, width=1.4)
        # An empty path highlights nothing, so the root is only drawn in the match role
        # when a lookup asks for it.
        on_path: set[str] = set()
        if self.path:
            on_path = {self.path[:end] for end in range(len(self.path) + 1)}
        ends = set(self.words)
        for prefix, (cx, cy) in centres.items():
            role = 'match' if prefix in on_path else 'plain'
            stroke_width, dashed = outline_for(role)
            canvas.circle(
                cx,
                cy,
                NODE_R,
                fill=fill_for(role),
                stroke_width=stroke_width,
                dashed=dashed,
            )
            if prefix in ends:
                canvas.circle(cx, cy, NODE_R + 4, fill='none')
            label = prefix[-1] if prefix else 'root'
            canvas.text(
                cx,
                cy,
                label,
                size=LABEL_SIZE if prefix else 12,
                fill=ink_for(role),
                bold=True,
            )
            anchors['node' + prefix] = (cx, cy)
        return anchors


@dataclass(frozen=True, slots=True)
class Row:
    """Views side by side, top-aligned.

    The anchors of view i are prefixed with 'v{i}.', for example 'v1.item0'.
    """

    views: Sequence[View]
    gap: float = 28.0

    def size(self) -> tuple[float, float]:
        sizes = [view.size() for view in self.views]
        width = sum(w for w, _ in sizes) + max(len(sizes) - 1, 0) * self.gap
        height = max((h for _, h in sizes), default=0.0)
        return width, height

    def draw(self, canvas: Canvas, x: float, y: float) -> Anchors:
        width, height = self.size()
        anchors: Anchors = {
            'top': (x + width / 2, y),
            'bottom': (x + width / 2, y + height),
        }
        left = x
        for index, view in enumerate(self.views):
            view_w, _ = view.size()
            for name, point in view.draw(canvas, left, y).items():
                anchors[f'v{index}.{name}'] = point
            left += view_w + self.gap
        return anchors
