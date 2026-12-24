# LeetCode Python

A structured collection of LeetCode problem solutions implemented in Python.

The repository focuses on understanding algorithmic patterns, writing clean solutions, analyzing time and space complexity, and documenting problem-solving approaches.

## Repository Navigation

| Section | Description | Index |
|---|---|---|
| Daily Problems | Easy problems with explanations | [Daily Problems](src/leetcode_python/daily/README.md) |
| Easy | Easy-level problems, in learning order | [Easy Problems](src/leetcode_python/daily/easy/README.md) |
| Catalogue | Patterns and data structures, with the problems that use them | [Catalogue](src/leetcode_python/catalogue/README.md) |
| Utilities | Data structures used by the solutions | [Utilities](src/leetcode_python/utils/) |

## Project Structure

```text
.
├── src/leetcode_python/
│   ├── daily/
│   │   └── easy/
│   ├── catalogue/
│   └── utils/
├── tools/
│   ├── docs-components/
│   └── figures/
└── Makefile
```

- `daily/easy/` holds the solutions, their Markdown explanations and their figures.
- `catalogue/` explains each pattern and data structure, and lists the problems that use it.
- `utils/` holds the linked list and binary tree helpers used by the solutions.
- `tools/` holds the walk figure renderer, the data structure components that draw
  it, and the interactive step viewer used in the documentation.

## Problem Organization

Problems use consistent naming conventions:

| Prefix | Purpose |
|---|---|
| `E####` | Regular Easy problems |
| `S####` | Subscription problems |
| `LC####` | Original LeetCode problem ID |

Each regular problem has:

- A Python implementation of the optimized solution, with its tests.
- A Markdown explanation: the pattern, a brute force (naive) solution, the optimized
  solution, the step-by-step walkthrough, implementation details, complexity, and tests.
- Figures for the brute force and the optimized approaches: a flow chart and a step walk.

## Development

This project uses [uv](https://docs.astral.sh/uv/) for Python dependency and environment management.

```bash
uv sync
```

Run the quality checks (Ruff for Python, markdownlint for the Markdown):

```bash
make check
```

Run the tests of the documentation components and of the figure components:

```bash
make test-components
make test-figures
```

Regenerate the walk figures from their trace files. This needs no Docker:

```bash
make walks
```

Regenerate the PlantUML flow charts from their sources. This needs Docker:

```bash
make diagrams
```

Refer to individual problem files for executable solutions and their corresponding Markdown documentation.
