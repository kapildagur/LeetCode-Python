import argparse
import re
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LC_PROBLEMS = PROJECT_ROOT / 'src' / 'leetcode_python'

PROBLEM_PATTERN = re.compile(r'^[EMHD]\d+LC(?P<problem_id>\d{4})_.+\.py$')


def find_problem(problem_no: int) -> Path | None:
    """Find a LeetCode solution by its problem number."""

    problem_id = f'{problem_no:04d}'
    matches: list[Path] = []

    for problem_file in LC_PROBLEMS.rglob('*.py'):
        match = PROBLEM_PATTERN.match(problem_file.name)

        if match and match.group('problem_id') == problem_id:
            matches.append(problem_file)

    if len(matches) > 1:
        raise RuntimeError(
            f'Multiple solutions found for LC{problem_id}: '
            + ', '.join(str(path) for path in matches)
        )

    return matches[0] if matches else None


def main() -> None:
    parser = argparse.ArgumentParser(description='Execute a LeetCode Python solution.')

    parser.add_argument(
        'problem_no',
        type=int,
        help='LeetCode problem number (e.g. 69).',
    )

    args = parser.parse_args()

    if args.problem_no < 1:
        parser.error('Problem number must be a positive integer.')

    try:
        target_file = find_problem(args.problem_no)
    except RuntimeError as exc:
        parser.exit(1, f'Error: {exc}\n')

    if target_file is None:
        parser.exit(
            1,
            f'Problem LC{args.problem_no:04d} not found.\n',
        )

    print(f'Executing: {target_file}', flush=True)

    result = subprocess.run(
        [sys.executable, str(target_file)],
        check=False,
    )

    sys.exit(result.returncode)


if __name__ == '__main__':
    main()
