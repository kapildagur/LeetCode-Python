"""Data structure components that draw SVG figures from plain data.

The views draw one structure each, and a Walk joins steps with arrows. walk_from_trace
builds a Walk from a trace file. The package uses only the standard library.
"""

from __future__ import annotations

from .trace import walk_from_trace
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

__all__ = [
    'ArrayView',
    'Edge',
    'GraphView',
    'HeapView',
    'Item',
    'LinkedListView',
    'MapView',
    'MatrixView',
    'QueueView',
    'Row',
    'SetView',
    'Step',
    'StackView',
    'TreeView',
    'TrieView',
    'View',
    'Walk',
    'walk_from_trace',
]
