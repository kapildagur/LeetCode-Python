# LeetCode Python

A structured collection of LeetCode problem solutions implemented in Python.

The repository focuses on understanding algorithmic patterns, writing clean solutions, analyzing time and space complexity, and documenting problem-solving approaches.

## Repository Navigation

| Section | Description | Index |
|---|---|---|
| Daily Problems | Problems organized by difficulty | [Daily Problems](src/leetcode_python/daily/README.md) |
| Easy | Easy-level problems and explanations | [Easy Problems](src/leetcode_python/daily/easy/README.md) |
| Medium | Medium-level problems and explanations | [Medium Problems](src/leetcode_python/daily/medium/README.md) |
| Hard | Hard-level problems | [Hard Problems](src/leetcode_python/daily/hard/README.md) |
| Streak | Daily challenge solutions | [Streak](src/leetcode_python/streak/README.md) |
| Utilities | Reusable data structures and helpers | [Utilities](src/leetcode_python/utils/) |

## Project Structure

```text
src/leetcode_python/
├── daily/
│   ├── easy/
│   ├── medium/
│   └── hard/
├── streak/
└── utils/
```

## Problem Organization

Problems use consistent naming conventions:

| Prefix | Purpose |
|---|---|
| `E####` | Regular Easy problems |
| `M####` | Regular Medium problems |
| `H####` | Regular Hard problems |
| `S####` | Subscription problems |
| `D####` | Daily challenge / streak problems |
| `Q####` | Draft or temporary problem identifiers |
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
