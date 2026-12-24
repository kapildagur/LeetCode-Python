"""Tests for the data structure views, the walk renderer and the trace adapter."""

from __future__ import annotations

import contextlib
import io
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import walk_svg
from ds import (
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
    Step,
    TreeView,
    TrieView,
    View,
    Walk,
    walk_from_trace,
)
from ds.style import (
    CELL,
    CELL_RADIUS,
    DARK_SURFACE,
    FILL,
    FOUND,
    NODE_R,
    ROLE_LABEL,
    outline_for,
)
from ds.svg import Canvas, text_width
from ds.views import QUEUE_MIN_W
from ds.walk import wrap


def _canvas() -> Canvas:
    return Canvas(800, 600)


class ItemTests(unittest.TestCase):
    def test_default_role_is_plain(self) -> None:
        self.assertEqual(Item(1).role, 'plain')

    def test_unknown_role_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown role 'blue'"):
            Item('x', role='blue')


class ArrayViewTests(unittest.TestCase):
    def test_each_cell_is_one_cell_width_from_the_last(self) -> None:
        view = ArrayView([Item(2), Item(7), Item(11)])
        anchors = view.draw(_canvas(), 0, 0)
        self.assertAlmostEqual(anchors['item2'][0] - anchors['item0'][0], 2 * CELL)

    def test_empty_array_has_no_item_anchors(self) -> None:
        anchors = ArrayView([]).draw(_canvas(), 0, 0)
        self.assertEqual(set(anchors), {'top', 'bottom'})

    def test_width_follows_the_number_of_cells(self) -> None:
        cases = [(0, CELL), (1, CELL), (5, 5 * CELL)]
        for count, expected in cases:
            with self.subTest(count=count):
                view = ArrayView([Item(i) for i in range(count)])
                self.assertEqual(view.size()[0], expected)


class StackViewTests(unittest.TestCase):
    def test_top_item_is_drawn_above_the_bottom_item(self) -> None:
        view = StackView([Item('a'), Item('b')])
        anchors = view.draw(_canvas(), 0, 0)
        self.assertLess(anchors['item1'][1], anchors['item0'][1])


class SetViewTests(unittest.TestCase):
    def test_every_item_has_an_anchor_in_the_order_given(self) -> None:
        view = SetView([Item(3), Item(1), Item(2)])
        anchors = view.draw(_canvas(), 0, 0)
        xs = [anchors[f'item{i}'][0] for i in range(3)]
        self.assertEqual(xs, sorted(xs))


class MatrixViewTests(unittest.TestCase):
    def test_a_shorter_row_is_centred_under_the_wider_row(self) -> None:
        view = MatrixView([[Item(1)], [Item(2), Item(3)]])
        anchors = view.draw(_canvas(), 0, 0)
        middle = (anchors['item1_0'][0] + anchors['item1_1'][0]) / 2
        self.assertAlmostEqual(anchors['item0_0'][0], middle)


class LinkedListViewTests(unittest.TestCase):
    def test_a_cycle_target_outside_the_list_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'cycle_to 3'):
            LinkedListView([Item(1), Item(2)], cycle_to=3)

    def test_a_cycle_adds_room_for_the_arc(self) -> None:
        items = [Item(1), Item(2), Item(3)]
        plain = LinkedListView(items).size()[1]
        cyclic = LinkedListView(items, cycle_to=1).size()[1]
        self.assertGreater(cyclic, plain)


class TreeViewTests(unittest.TestCase):
    def test_a_lone_right_child_stays_on_the_right(self) -> None:
        anchors = TreeView([Item(1), None, Item(2)]).draw(_canvas(), 0, 0)
        self.assertLess(anchors['item0'][0], anchors['item2'][0])

    def test_a_lone_left_child_stays_on_the_left(self) -> None:
        anchors = TreeView([Item(1), Item(2), None]).draw(_canvas(), 0, 0)
        self.assertLess(anchors['item1'][0], anchors['item0'][0])

    def test_a_null_entry_takes_its_position_and_draws_no_node(self) -> None:
        # 1 has no left child; 2 is the right child, and 3 is the left child of 2.
        anchors = TreeView([Item(1), None, Item(2), Item(3)]).draw(_canvas(), 0, 0)
        self.assertNotIn('item1', anchors)
        self.assertLess(anchors['item3'][0], anchors['item2'][0])

    def test_children_sit_on_the_row_below_their_parent(self) -> None:
        anchors = TreeView([Item(1), Item(2), Item(3)]).draw(_canvas(), 0, 0)
        self.assertGreater(anchors['item1'][1], anchors['item0'][1])

    def test_empty_tree_has_no_nodes(self) -> None:
        for levels in ([], [None]):
            with self.subTest(levels=levels):
                anchors = TreeView(levels).draw(_canvas(), 0, 0)
                self.assertEqual(set(anchors), {'top', 'bottom'})


class GraphViewTests(unittest.TestCase):
    def test_an_edge_with_the_match_role_uses_the_found_colour(self) -> None:
        nodes = {'a': Item('a'), 'b': Item('b')}
        view = GraphView(nodes, edges=[Edge('a', 'b', 'match')])
        canvas = _canvas()
        view.draw(canvas, 0, 0)
        self.assertIn(FOUND, canvas.to_svg())

    def test_an_edge_to_an_unknown_node_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown node 'z'"):
            GraphView({'a': Item('a')}, edges=[Edge('a', 'z')])

    def test_a_self_loop_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'self-loop'):
            Edge('a', 'a')

    def test_every_node_has_an_anchor_inside_the_size(self) -> None:
        nodes = {str(i): Item(i) for i in range(5)}
        view = GraphView(nodes)
        width, height = view.size()
        anchors = view.draw(_canvas(), 0, 0)
        for node in nodes:
            x, y = anchors[f'item{node}']
            self.assertTrue(0 <= x <= width and 0 <= y <= height)


class MapViewTests(unittest.TestCase):
    def test_every_entry_has_an_anchor(self) -> None:
        view = MapView('count', [('a', 1, 'plain'), ('b', 2, 'match')])
        anchors = view.draw(_canvas(), 0, 0)
        self.assertIn('entry0', anchors)
        self.assertIn('entry1', anchors)


class RowTests(unittest.TestCase):
    def test_anchors_of_each_view_are_prefixed_by_its_index(self) -> None:
        row = Row([ArrayView([Item(1)]), ArrayView([Item(2)])])
        anchors = row.draw(_canvas(), 0, 0)
        self.assertGreater(anchors['v1.item0'][0], anchors['v0.item0'][0])


class WrapTests(unittest.TestCase):
    def test_empty_text_has_no_lines(self) -> None:
        self.assertEqual(wrap('   ', 100, 14), [])

    def test_wrapped_lines_keep_every_word_in_order(self) -> None:
        text = 'the quick brown fox jumps over the lazy dog ' * 4
        lines = wrap(text, 120, 14)
        self.assertGreater(len(lines), 1)
        self.assertEqual(' '.join(lines).split(), text.split())

    def test_each_line_fits_the_width_unless_one_word_is_too_wide(self) -> None:
        lines = wrap('a b c dddddddddddddddddddddddddd e f', 80, 14)
        for line in lines:
            with self.subTest(line=line):
                fits = text_width(line, 14) <= 80
                self.assertTrue(fits or ' ' not in line)


class WalkTests(unittest.TestCase):
    def _steps(self, count: int) -> list[Step]:
        return [
            Step(f'step {i}', ArrayView([Item(i)]), transition=f'to {i + 1}')
            for i in range(count)
        ]

    def test_one_arrow_joins_each_pair_of_steps(self) -> None:
        svg = Walk('Walk', self._steps(3)).to_svg()
        self.assertEqual(svg.count('marker-end="url(#arrow)"'), 2)

    def test_the_transition_text_is_drawn(self) -> None:
        svg = Walk('Walk', self._steps(2)).to_svg()
        self.assertIn('to 1', svg)

    def test_caption_text_is_escaped(self) -> None:
        svg = Walk('Walk', [Step('<b>x</b>', ArrayView([Item(1)]))]).to_svg()
        self.assertIn('&lt;b&gt;x&lt;/b&gt;', svg)

    def test_output_is_well_formed_xml(self) -> None:
        svg = Walk('Walk', self._steps(2), legend=[('match', 'found')]).to_svg()
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith('svg'))

    def test_a_walk_without_steps_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'at least one step'):
            Walk('Walk', [])

    def test_an_unknown_legend_role_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'unknown role'):
            Walk('Walk', self._steps(1), legend=[('blue', 'nope')])


def _trace(**overrides: object) -> dict[str, Any]:
    trace: dict[str, Any] = {
        'version': 1,
        'title': 'Demo',
        'steps': [
            {
                'caption': 'first',
                'cells': [
                    {'value': 2, 'role': 'i'},
                    {'value': 7, 'role': 'plain', 'pointer': 'j'},
                ],
            },
        ],
    }
    trace.update(overrides)
    return trace


class TraceTests(unittest.TestCase):
    def test_an_array_trace_gives_one_step_per_entry(self) -> None:
        trace = _trace()
        trace['steps'] = trace['steps'] + trace['steps']
        walk = walk_from_trace(trace)
        self.assertEqual(len(walk.steps), 2)
        self.assertEqual(walk.title, 'Demo')

    def test_a_tree_trace_reads_null_as_a_missing_node(self) -> None:
        trace = _trace(structure='tree')
        trace['steps'] = [
            {
                'caption': 'tree',
                'cells': [
                    {'value': 1},
                    {'value': 2},
                    {'value': 'null'},
                    {'value': 3},
                ],
            }
        ]
        view = walk_from_trace(trace).steps[0].view
        anchors = view.draw(_canvas(), 0, 0)
        self.assertNotIn('item2', anchors)
        self.assertIn('item3', anchors)

    def test_a_matrix_trace_groups_cells_by_row(self) -> None:
        trace = _trace(structure='matrix')
        trace['steps'] = [
            {
                'caption': 'rows',
                'cells': [
                    {'value': 1, 'row': 0},
                    {'value': 1, 'row': 1},
                    {'value': 2, 'row': 1},
                ],
            }
        ]
        anchors = walk_from_trace(trace).steps[0].view.draw(_canvas(), 0, 0)
        self.assertEqual({'item0_0', 'item1_0', 'item1_1'} - set(anchors), set())

    def test_a_graph_trace_builds_its_edges(self) -> None:
        trace = _trace(structure='graph')
        trace['steps'] = [
            {
                'caption': 'graph',
                'graph': {
                    'nodes': [{'id': 'a'}, {'id': 'b', 'label': 'B', 'role': 'match'}],
                    'edges': [{'from': 'a', 'to': 'b', 'role': 'match'}],
                },
            }
        ]
        svg = walk_from_trace(trace).to_svg()
        self.assertIn(FOUND, svg)

    def test_a_map_is_drawn_beside_its_structure(self) -> None:
        trace = _trace()
        trace['steps'][0]['map'] = {
            'header': 'seen',
            'entries': [{'key': 2, 'value': 0, 'role': 'stored'}],
        }
        view = walk_from_trace(trace).steps[0].view
        self.assertIsInstance(view, Row)

    def test_a_missing_caption_names_the_step(self) -> None:
        trace = _trace()
        trace['steps'] = [{'cells': []}, {'cells': []}]
        with self.assertRaisesRegex(ValueError, "step 1 has no 'caption'"):
            walk_from_trace(trace)

    def test_an_unknown_structure_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown structure 'hash-table'"):
            walk_from_trace(_trace(structure='hash-table'))

    def test_a_trace_without_steps_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'non-empty'):
            walk_from_trace(_trace(steps=[]))

    def test_the_legend_is_built_from_the_roles_used(self) -> None:
        walk = walk_from_trace(_trace())
        self.assertEqual(
            walk.legend,
            [('plain', 'not in this step'), ('i', 'current element')],
        )


class CommandLineTests(unittest.TestCase):
    def test_a_trace_file_becomes_an_svg_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            trace_path = Path(folder) / 'trace.json'
            out_path = Path(folder) / 'walk.svg'
            trace_path.write_text(json.dumps(_trace()), encoding='utf-8')
            status = walk_svg.main([str(trace_path), str(out_path)])
            self.assertEqual(status, 0)
            self.assertTrue(out_path.read_text(encoding='utf-8').startswith('<?xml'))

    def test_a_missing_trace_file_fails_without_writing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            out_path = Path(folder) / 'walk.svg'
            absent = str(Path(folder) / 'absent.json')
            with contextlib.redirect_stderr(io.StringIO()) as errors:
                status = walk_svg.main([absent, str(out_path)])
            self.assertEqual(status, 1)
            self.assertIn('absent.json', errors.getvalue())
            self.assertFalse(out_path.exists())

    def test_wrong_arguments_return_a_usage_status(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(walk_svg.main([]), 2)


class QueueViewTests(unittest.TestCase):
    def test_the_ends_are_labelled_front_and_back(self) -> None:
        canvas = _canvas()
        QueueView([Item(1), Item(2), Item(3)]).draw(canvas, 0, 0)
        svg = canvas.to_svg()
        self.assertIn('>front<', svg)
        self.assertIn('>back<', svg)

    def test_items_run_from_the_front_on_the_left(self) -> None:
        anchors = QueueView([Item(1), Item(2), Item(3)]).draw(_canvas(), 0, 0)
        self.assertLess(anchors['item0'][0], anchors['item1'][0])
        self.assertLess(anchors['item1'][0], anchors['item2'][0])

    def test_an_empty_queue_says_so(self) -> None:
        canvas = _canvas()
        anchors = QueueView([]).draw(canvas, 0, 0)
        self.assertEqual(set(anchors), {'top', 'bottom'})
        self.assertIn('>empty<', canvas.to_svg())

    def test_a_short_queue_is_as_wide_as_the_minimum(self) -> None:
        self.assertGreaterEqual(QueueView([Item(1)]).size()[0], QUEUE_MIN_W)


class HeapViewTests(unittest.TestCase):
    def test_children_sit_one_level_below_their_parent(self) -> None:
        anchors = HeapView([Item(1), Item(2), Item(3)]).draw(_canvas(), 0, 0)
        self.assertGreater(anchors['item1'][1], anchors['item0'][1])
        self.assertGreater(anchors['item2'][1], anchors['item0'][1])

    def test_positions_follow_the_array_children_rule(self) -> None:
        values = [Item(v) for v in range(7)]
        anchors = HeapView(values).draw(_canvas(), 0, 0)
        # Position 1 has children 3 and 4, and position 2 has children 5 and 6.
        self.assertLess(anchors['item3'][0], anchors['item1'][0])
        self.assertLess(anchors['item1'][0], anchors['item4'][0])
        self.assertLess(anchors['item4'][0], anchors['item2'][0])

    def test_the_array_row_holds_every_item_below_the_tree(self) -> None:
        anchors = HeapView([Item(v) for v in range(5)]).draw(_canvas(), 0, 0)
        for position in range(5):
            self.assertIn(f'cell{position}', anchors)
            self.assertGreater(anchors[f'cell{position}'][1], anchors['item0'][1])

    def test_an_empty_heap_says_so(self) -> None:
        canvas = _canvas()
        HeapView([]).draw(canvas, 0, 0)
        self.assertIn('>empty<', canvas.to_svg())


class TrieViewTests(unittest.TestCase):
    def test_a_shared_prefix_is_one_node(self) -> None:
        anchors = TrieView(['car', 'cat']).draw(_canvas(), 0, 0)
        nodes = {key for key in anchors if key.startswith('node')}
        self.assertEqual(nodes, {'node', 'nodec', 'nodeca', 'nodecar', 'nodecat'})

    def test_a_parent_sits_over_the_middle_of_its_children(self) -> None:
        anchors = TrieView(['car', 'cat']).draw(_canvas(), 0, 0)
        middle = (anchors['nodecar'][0] + anchors['nodecat'][0]) / 2
        self.assertAlmostEqual(anchors['nodeca'][0], middle)

    def test_each_word_end_draws_a_ring(self) -> None:
        svg = _svg_of(TrieView(['ca', 'cat']))
        self.assertEqual(svg.count(f'r="{NODE_R + 4}"'), 2)

    def test_the_path_nodes_use_the_match_role(self) -> None:
        svg = _svg_of(TrieView(['cat', 'dog'], path='ca'))
        self.assertEqual(_elements_filled(svg, FILL['match']), 3)

    def test_an_empty_path_highlights_no_node(self) -> None:
        svg = _svg_of(TrieView(['cat', 'dog']))
        self.assertEqual(_elements_filled(svg, FILL['match']), 0)

    def test_an_empty_word_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'empty word'):
            TrieView(['cat', ''])

    def test_no_words_draws_the_root_alone(self) -> None:
        anchors = TrieView([]).draw(_canvas(), 0, 0)
        self.assertEqual({key for key in anchors if key.startswith('node')}, {'node'})


def _elements_filled(svg: str, colour: str) -> int:
    """Count the shapes drawn in a colour. The theme rules in <style> do not count."""
    return len(re.findall(rf'<(?:rect|circle)\b[^>]* fill="{colour}"', svg))


def _svg_of(view: View) -> str:
    canvas = _canvas()
    view.draw(canvas, 0, 0)
    return canvas.to_svg()


class CanvasTitleTests(unittest.TestCase):
    def test_a_title_names_the_figure_and_escapes_it(self) -> None:
        svg = Canvas(10, 10, title='A & B').to_svg()
        self.assertIn('role="img"', svg)
        self.assertIn('aria-label="A &amp; B"', svg)
        self.assertIn('<title>A &amp; B</title>', svg)

    def test_a_canvas_without_a_title_has_no_label(self) -> None:
        svg = Canvas(10, 10).to_svg()
        self.assertNotIn('aria-label', svg)
        self.assertNotIn('<title>', svg)

    def test_a_walk_passes_its_title_to_the_canvas(self) -> None:
        svg = Walk('Demo', [Step('one', ArrayView([Item(1)]))]).to_svg()
        self.assertIn('<title>Demo</title>', svg)


class DirectoryRenderTests(unittest.TestCase):
    def test_each_trace_in_a_directory_is_rendered_beside_it(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            nested = Path(folder) / 'easy'
            nested.mkdir()
            (nested / 'a.trace.json').write_text(json.dumps(_trace()), encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                status = walk_svg.main([folder])
            self.assertEqual(status, 0)
            self.assertTrue((nested / 'a-walk.svg').exists())

    def test_a_bad_trace_fails_but_the_others_are_rendered(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'good.trace.json').write_text(
                json.dumps(_trace()), encoding='utf-8'
            )
            bad = _trace(structure='hash-table')
            (root / 'bad.trace.json').write_text(json.dumps(bad), encoding='utf-8')
            with (
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()) as errors,
            ):
                status = walk_svg.main([folder])
            self.assertEqual(status, 1)
            self.assertTrue((root / 'good-walk.svg').exists())
            self.assertFalse((root / 'bad-walk.svg').exists())
            self.assertIn('bad.trace.json', errors.getvalue())


class NewStructureTraceTests(unittest.TestCase):
    def test_a_queue_trace_builds_a_queue(self) -> None:
        trace = _trace(structure='queue')
        self.assertIsInstance(walk_from_trace(trace).steps[0].view, QueueView)

    def test_a_heap_trace_builds_a_heap(self) -> None:
        trace = _trace(structure='heap')
        self.assertIsInstance(walk_from_trace(trace).steps[0].view, HeapView)

    def test_a_trie_trace_reads_its_words_and_path(self) -> None:
        trace = _trace(structure='trie')
        trace['steps'] = [{'caption': 'lookup', 'words': ['cat', 'dog'], 'path': 'ca'}]
        view = walk_from_trace(trace).steps[0].view
        self.assertIsInstance(view, TrieView)
        self.assertEqual(view.words, ['cat', 'dog'])
        self.assertEqual(view.path, 'ca')

    def test_a_trie_path_adds_the_match_role_to_the_legend(self) -> None:
        trace = _trace(structure='trie')
        trace['steps'] = [{'caption': 'lookup', 'words': ['cat'], 'path': 'ca'}]
        self.assertIn(('match', ROLE_LABEL['match']), walk_from_trace(trace).legend)


class ThemeAndOutlineTests(unittest.TestCase):
    def test_every_figure_carries_a_dark_theme_in_a_media_query(self) -> None:
        svg = Canvas(10, 10).to_svg()
        self.assertIn('@media (prefers-color-scheme: dark)', svg)
        self.assertIn(f'.surface{{fill:{DARK_SURFACE}}}', svg)

    def test_the_surface_is_a_class_so_the_theme_can_change_it(self) -> None:
        self.assertIn('<rect class="surface"', Canvas(10, 10).to_svg())

    def test_a_second_element_has_a_dashed_outline(self) -> None:
        svg = _svg_of(ArrayView([Item(1, 'j')]))
        self.assertRegex(svg, r'<rect[^>]* stroke-width="2.0"[^>]* stroke-dasharray')

    def test_a_matching_element_has_a_thick_outline(self) -> None:
        svg = _svg_of(ArrayView([Item(1, 'match')]))
        self.assertRegex(svg, r'<rect[^>]* stroke-width="3.0"')

    def test_cells_share_one_corner_radius(self) -> None:
        svg = _svg_of(ArrayView([Item(1), Item(2)]))
        self.assertEqual(svg.count(f'rx="{CELL_RADIUS:.1f}"'), 2)

    def test_an_unknown_role_has_no_outline(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown role 'blue'"):
            outline_for('blue')


if __name__ == '__main__':
    unittest.main()
