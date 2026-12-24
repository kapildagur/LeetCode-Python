# LeetCode Python

A structured collection of LeetCode problem solutions implemented in Python.

The repository focuses on understanding algorithmic patterns, writing clean solutions, analyzing time and space complexity, and documenting problem-solving approaches.

## Repository Navigation

| Section | Description | Index |
|---|---|---|
| Daily Problems | Easy problems with explanations | [Daily Problems](src/leetcode_python/daily/README.md) |
| Easy | Easy-level problems and explanations | [Easy Problems](src/leetcode_python/daily/easy/README.md) |
| Utilities | Data structures used by the solutions | [Utilities](src/leetcode_python/utils/) |

## Project Structure

```text
src/leetcode_python/
├── daily/
│   └── easy/
└── utils/
```

## Problem Organization

Problems use consistent naming conventions:

| Prefix | Purpose |
|---|---|
| `E####` | Regular Easy problems |
| `S####` | Subscription problems |
| `LC####` | Original LeetCode problem ID |

Each regular solved problem contains:

- A Python implementation.
- A Markdown explanation.
- Algorithmic pattern identification.
- Approach and implementation details.
- Time and space complexity analysis.
- Example walkthroughs and tests.

## Development

This project uses [uv](https://docs.astral.sh/uv/) for Python dependency and environment management.

```bash
uv sync
```

Run the project checks:

```bash
make lint
make test
```

Refer to individual problem files for executable solutions and their corresponding Markdown documentation.
