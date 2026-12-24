# Binary tree

Nodes with at most two children, visited with depth-first or breadth-first search.

Nodes with at most two children. Most problems visit the tree with depth-first search,
or by level with breadth-first search.

## How the pattern works

A binary tree node holds a value and at most two children, called left and right. Most
tree problems are recursive. The answer for a node is built from the answers of its two
children, and an empty child gives the base case. The recursion reaches the leaves first.

The walk below follows one node and its children in a small tree. The leaves are the
base cases, and the answers flow up from them.

![Flow of the binary tree pattern](diagrams/binary-tree-pattern.svg)

![Walk of the binary tree pattern](diagrams/binary-tree-pattern-walk.svg)

## Recognise the pattern

**Use it when** the input is hierarchical: a path from root to leaf, the height, or a
comparison of two shapes.

**Shape:** a function that answers for a node, using the answers for its children.

**Complexity:** O(n) time for a full visit. Space is O(h) for recursion.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0017 | 0094 | Binary Tree Inorder Traversal | DFS / Recursion | [Python](../daily/easy/E0017LC0094_binary-tree-inorder-traversal.py) | [Docs](../daily/easy/E0017.md) |
| 2 | E0018 | 0100 | Same Tree | DFS / Stack | [Python](../daily/easy/E0018LC0100_same-tree.py) | [Docs](../daily/easy/E0018.md) |
| 3 | E0019 | 0101 | Symmetric Tree | DFS / Recursion | [Python](../daily/easy/E0019LC0101_symmetric-tree.py) | [Docs](../daily/easy/E0019.md) |
| 4 | E0020 | 0104 | Maximum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0020LC0104_maximum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0020.md) |
| 5 | E0021 | 0108 | Convert Sorted Array to Binary Search Tree | Divide and Conquer | [Python](../daily/easy/E0021LC0108_convert-sorted-array-to-binary-search-tree.py) | [Docs](../daily/easy/E0021.md) |
| 6 | E0022 | 0110 | Balanced Binary Tree | DFS / Bottom-Up | [Python](../daily/easy/E0022LC0110_balanced-binary-tree.py) | [Docs](../daily/easy/E0022.md) |
| 7 | E0023 | 0111 | Minimum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0023LC0111_minimum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0023.md) |
| 8 | E0024 | 0112 | Path Sum | DFS / Recursion | [Python](../daily/easy/E0024LC0112_path-sum.py) | [Docs](../daily/easy/E0024.md) |
| 9 | E0031 | 0144 | Binary Tree Preorder Traversal | DFS / Recursion | [Python](../daily/easy/E0031LC0144_binary-tree-preorder-traversal.py) | [Docs](../daily/easy/E0031.md) |
| 10 | E0032 | 0145 | Binary Tree Postorder Traversal | DFS / Recursion | [Python](../daily/easy/E0032LC0145_binary-tree-postorder-traversal.py) | [Docs](../daily/easy/E0032.md) |

**Revision check:** write the order of the three traversals for the same tree.
