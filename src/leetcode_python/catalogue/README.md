# Catalogue of patterns and data structures

This index lists the patterns and data structures used in the solutions. Each topic has
its own page. The page explains the topic, then lists the problems that use it under
Easy, Medium and Hard. The problems are in the same order as the level indexes, for
example [daily/easy/README.md](../daily/easy/README.md).

Medium and Hard problems are not published yet. Their rows appear on the same pages
when they are.

## Patterns

| Topic | What it is |
| --- | --- |
| [Two pointers](two-pointers.md) | Two indexes move through one sequence, from the ends or in the same direction. |
| [Binary search](binary-search.md) | Halve a sorted range until the first value that satisfies a condition is found. |
| [Dynamic programming](dynamic-programming.md) | Reuse answers to smaller problems, keeping only the values still needed. |
| [Depth-first search](depth-first-search.md) | Visit a tree by going as deep as possible, combining the children's answers. |
| [Breadth-first search](breadth-first-search.md) | Visit a tree level by level, building each level from the one above. |
| [Divide and conquer](divide-and-conquer.md) | Split the input in two, solve each half, and join the results. |
| [Bit manipulation](bit-manipulation.md) | Use the bits of an integer: XOR cancels pairs, and n & (n - 1) clears a bit. |
| [Floyd's cycle detection](floyds-cycle-detection.md) | Two pointers at different speeds meet inside a cycle. |
| [Newton's method](newtons-method.md) | Improve an estimate with a formula that approaches the root. |
| [Boyer-Moore majority vote](boyer-moore-majority-vote.md) | Cancel different values against each other; the majority survives. |

## Data structures

| Topic | What it is |
| --- | --- |
| [Array](array.md) | A sequence of values read by index, with in-place writes and rebuilt results. |
| [String](string.md) | A sequence of characters, handled with the array moves and character tests. |
| [Hash table](hash-table.md) | A dictionary that answers "have I seen this key?" in O(1) on average. |
| [Linked list](linked-list.md) | Nodes that point to the next one, walked and relinked with a few pointers. |
| [Binary tree](binary-tree.md) | Nodes with at most two children, visited with depth-first or breadth-first search. |
| [Binary search tree](binary-search-tree.md) | A binary tree where left values are smaller and right values are larger. |
| [Stack](stack.md) | A last-in, first-out list for values that wait for a later match. |
| [Trie](trie.md) | A tree of characters that shares prefixes between words. |
