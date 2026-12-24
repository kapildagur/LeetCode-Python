# Categories

This folder groups the problems by the pattern they use and by the data structure they
work on. Each category holds symbolic links to the problem files in the learning
sequence, so a problem is stored once and appears under each category that applies.

The sequence in `daily/` is the source of truth. Edit a problem there, never through a
link.

## Layout

The categories follow the same three levels as the series: Easy, Medium and Hard.

```text
categories/
├── easy/
│   ├── patterns/
│   │   └── <topic-slug>/
│   └── data-structures/
│       └── <topic-slug>/
├── medium/
│   ├── patterns/
│   └── data-structures/
└── hard/
    ├── patterns/
    └── data-structures/
```

The medium and hard folders are filled when those problems are published. Git does not
track empty folders, so they appear in the repository with their first problem.

Each category folder links the problem's Python file, its Markdown explanation and its
figures.

## Naming

Category names are the topic slugs from the LeetCode problem metadata, for example
`two-pointers` or `hash-table`. The metadata comes from the
[Zanger67/leetcode-question-data](https://github.com/Zanger67/leetcode-question-data/)
dataset.

A topic is a pattern when it names a technique, such as `two-pointers` or
`dynamic-programming`. It is a data structure when it names a structure, such as
`array` or `linked-list`. Topics that only describe the problem, such as `math`, are
not used as categories.

## Current categories (Easy)

| Kind | Category | Problems |
| --- | --- | --- |
| Pattern | `binary-search` | E0010, E0013 |
| Pattern | `bit-manipulation` | E0029, E0037, E0038 |
| Pattern | `boyer-moore-majority-vote-algorithm` | E0035 |
| Pattern | `breadth-first-search` | E0018, E0019, E0020, E0023, E0024 |
| Pattern | `depth-first-search` | E0017, E0018, E0019, E0020, E0022, E0023, E0024, E0031, E0032 |
| Pattern | `divide-and-conquer` | E0021, E0035, E0037, E0038 |
| Pattern | `dynamic-programming` | E0014, E0025, E0026, E0027 |
| Pattern | `floyds-cycle-finding-algorithm` | E0030, E0039 |
| Pattern | `newtons-method` | E0013 |
| Pattern | `two-pointers` | E0007, E0008, E0009, E0016, E0028, E0030, E0033, E0039 |
| Data structure | `array` | E0001, E0004, E0007, E0008, E0010, E0012, E0016, E0021, E0025, E0026, E0027, E0029, E0035 |
| Data structure | `binary-search-tree` | E0021 |
| Data structure | `binary-tree` | E0017, E0018, E0019, E0020, E0021, E0022, E0023, E0024, E0031, E0032 |
| Data structure | `hash-table` | E0001, E0003, E0030, E0033, E0035, E0039 |
| Data structure | `linked-list` | E0006, E0015, E0030, E0033 |
| Data structure | `stack` | E0005, E0017, E0031, E0032 |
| Data structure | `string` | E0003, E0004, E0005, E0009, E0011, E0028, E0034, E0036 |
| Data structure | `trie` | E0004 |
