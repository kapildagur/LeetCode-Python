# Depth-first search

Visit a tree by going as deep as possible, combining the children's answers.

Visit a tree by going as deep as possible before moving to the next branch. Recursion
uses the call stack, and an explicit stack does the same job.

## How the pattern works

Depth-first search follows one branch to its end before it returns to try the next
branch. In a tree, the recursion keeps the path from the root to the current node on
the call stack, so no other structure is needed. The visit order decides the use.
Preorder visits a node before its children. Inorder visits the left subtree, then the
node, then the right subtree. Postorder visits a node after both children.

The walk below runs a preorder visit on a small tree. The left subtree of the root is
finished before the right subtree starts.

![Flow of the depth-first search pattern](diagrams/depth-first-search-pattern.svg)

![Walk of the depth-first search pattern](diagrams/depth-first-search-pattern-walk.svg)

## Recognise the pattern

**Use it when** you must visit every node, combine the answers of the children, or
follow one path from the root to a leaf.

**Shape: return a value from the children.**

```python
def depth(node):
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))
```

**Complexity:** O(n) time for a tree with n nodes. Recursion uses O(h) space, where h is
the height of the tree.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0017 | 0094 | Binary Tree Inorder Traversal | DFS / Recursion | [Python](../daily/easy/E0017LC0094_binary-tree-inorder-traversal.py) | [Docs](../daily/easy/E0017.md) |
| 2 | E0018 | 0100 | Same Tree | DFS / Stack | [Python](../daily/easy/E0018LC0100_same-tree.py) | [Docs](../daily/easy/E0018.md) |
| 3 | E0019 | 0101 | Symmetric Tree | DFS / Recursion | [Python](../daily/easy/E0019LC0101_symmetric-tree.py) | [Docs](../daily/easy/E0019.md) |
| 4 | E0020 | 0104 | Maximum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0020LC0104_maximum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0020.md) |
| 5 | E0022 | 0110 | Balanced Binary Tree | DFS / Bottom-Up | [Python](../daily/easy/E0022LC0110_balanced-binary-tree.py) | [Docs](../daily/easy/E0022.md) |
| 6 | E0023 | 0111 | Minimum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0023LC0111_minimum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0023.md) |
| 7 | E0024 | 0112 | Path Sum | DFS / Recursion | [Python](../daily/easy/E0024LC0112_path-sum.py) | [Docs](../daily/easy/E0024.md) |
| 8 | E0031 | 0144 | Binary Tree Preorder Traversal | DFS / Recursion | [Python](../daily/easy/E0031LC0144_binary-tree-preorder-traversal.py) | [Docs](../daily/easy/E0031.md) |
| 9 | E0032 | 0145 | Binary Tree Postorder Traversal | DFS / Recursion | [Python](../daily/easy/E0032LC0145_binary-tree-postorder-traversal.py) | [Docs](../daily/easy/E0032.md) |

**Revision check:** why does Minimum Depth need special handling for a node with one
