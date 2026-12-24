# Binary search tree

A binary tree where left values are smaller and right values are larger.

A binary tree where each left descendant is smaller than the node, and each right
descendant is larger.

## How the pattern works

A binary search tree keeps every value in the left subtree of a node smaller than the node,
and every value in the right subtree larger. A search starts at the root and goes left
or right at each node, so it visits one node per level. Its cost is the height of the
tree, which is about log2(n) when the tree is balanced and n when the values arrive in
sorted order.

The walk below searches for 3 in a small tree with root 4.

![Flow of the binary search tree pattern](diagrams/binary-search-tree-pattern.svg)

![Walk of the binary search tree pattern](diagrams/binary-search-tree-pattern-walk.svg)

## Recognise the pattern

**Use it when** the values are ordered and you need search, insert or a sorted walk.

**Shape:** a sorted array becomes a balanced tree if the middle value is the root, and
each half forms a subtree.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0021 | 0108 | Convert Sorted Array to Binary Search Tree | Divide and Conquer | [Python](../daily/easy/E0021LC0108_convert-sorted-array-to-binary-search-tree.py) | [Docs](../daily/easy/E0021.md) |

**Revision check:** why does an in-order walk of a binary search tree give sorted
