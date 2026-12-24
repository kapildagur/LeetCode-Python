"""Render trace files as walk SVG figures.

Usage:
    python tools/figures/walk_svg.py TRACE.json OUT.svg
    python tools/figures/walk_svg.py DIRECTORY

With a directory, every *.trace.json under it is rendered to a sibling file named
<stem>-walk.svg, the name the Markdown pages link to.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from ds import walk_from_trace

TRACE_SUFFIX = '.trace.json'


def _render(trace_path: Path, out_path: Path) -> None:
    """Write the SVG for one trace file. Raises OSError, ValueError or KeyError."""
    trace = json.loads(trace_path.read_text(encoding='utf-8'))
    out_path.write_text(walk_from_trace(trace).to_svg(), encoding='utf-8')


def _render_directory(root: Path) -> int:
    """Render every trace under root. A failed trace is reported and the rest go on."""
    failures = 0
    paths = sorted(root.rglob(f'*{TRACE_SUFFIX}'))
    for trace_path in paths:
        stem = trace_path.name[: -len(TRACE_SUFFIX)]
        out_path = trace_path.with_name(f'{stem}-walk.svg')
        try:
            _render(trace_path, out_path)
        except (OSError, ValueError, KeyError) as error:
            print(f'{trace_path}: {error}', file=sys.stderr)
            failures += 1
    print(f'wrote {len(paths) - failures} of {len(paths)} walk figure(s)')
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    """Render the figures named in argv. Returns the exit status."""
    if len(argv) == 1 and Path(argv[0]).is_dir():
        return _render_directory(Path(argv[0]))
    if len(argv) != 2:
        print(
            'usage: walk_svg.py TRACE.json OUT.svg | walk_svg.py DIRECTORY',
            file=sys.stderr,
        )
        return 2
    trace_path, out_path = Path(argv[0]), Path(argv[1])
    try:
        _render(trace_path, out_path)
    except (OSError, ValueError, KeyError) as error:
        print(f'{trace_path}: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
