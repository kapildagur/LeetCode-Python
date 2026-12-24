"""Tests for the dark theme of the PlantUML flow charts."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import theme_svg

PLAIN = '<svg xmlns="http://www.w3.org/2000/svg"><defs/><g/></svg>\n'


class DarkThemeTests(unittest.TestCase):
    def test_the_dark_block_follows_the_colour_scheme(self) -> None:
        themed = theme_svg.add_dark_theme(PLAIN)
        self.assertIn('@media (prefers-color-scheme: dark)', themed)
        self.assertIn('<rect class="surface"', themed)

    def test_text_and_node_fills_have_dark_rules(self) -> None:
        themed = theme_svg.add_dark_theme(PLAIN)
        self.assertIn('[fill="#000"]{fill:#f1f3f4}', themed)
        self.assertIn('[fill="#F1F1F1"]{fill:#3c4043}', themed)

    def test_lines_override_the_inline_stroke_with_important(self) -> None:
        themed = theme_svg.add_dark_theme(PLAIN)
        self.assertIn('[style*="stroke:#181818"]{stroke:#9aa0a6 !important}', themed)

    def test_running_twice_gives_the_same_document(self) -> None:
        once = theme_svg.add_dark_theme(PLAIN)
        self.assertEqual(theme_svg.add_dark_theme(once), once)

    def test_a_document_without_defs_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, 'exactly one <defs/>'):
            theme_svg.add_dark_theme('<svg/>')


class DirectoryTests(unittest.TestCase):
    def test_each_sibling_svg_of_a_puml_file_is_themed(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'a.puml').write_text('@startuml\n@enduml\n', encoding='utf-8')
            (root / 'a.svg').write_text(PLAIN, encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                status = theme_svg.main([folder])
            self.assertEqual(status, 0)
            self.assertIn(
                'id="dark-theme"', (root / 'a.svg').read_text(encoding='utf-8')
            )

    def test_a_puml_without_its_svg_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / 'b.puml').write_text(
                '@startuml\n@enduml\n', encoding='utf-8'
            )
            with (
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                status = theme_svg.main([folder])
            self.assertEqual(status, 1)

    def test_wrong_arguments_return_a_usage_status(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(theme_svg.main([]), 2)


if __name__ == '__main__':
    unittest.main()
