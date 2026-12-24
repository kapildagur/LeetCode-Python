# Depth-first search

Visit a tree by going as deep as possible, combining the children's answers.

Visit a tree by going as deep as possible before moving to the next branch. Recursion
uses the call stack, and an explicit stack does the same job.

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

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0017 | 0094 | Binary Tree Inorder Traversal | DFS / Recursion | [Python](../daily/easy/E0017LC0094_binary-tree-inorder-traversal.py) | [Docs](../daily/easy/E0017.md) |
| E0018 | 0100 | Same Tree | DFS / Stack | [Python](../daily/easy/E0018LC0100_same-tree.py) | [Docs](../daily/easy/E0018.md) |
| E0019 | 0101 | Symmetric Tree | DFS / Recursion | [Python](../daily/easy/E0019LC0101_symmetric-tree.py) | [Docs](../daily/easy/E0019.md) |
| E0020 | 0104 | Maximum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0020LC0104_maximum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0020.md) |
| E0022 | 0110 | Balanced Binary Tree | DFS / Bottom-Up | [Python](../daily/easy/E0022LC0110_balanced-binary-tree.py) | [Docs](../daily/easy/E0022.md) |
| E0023 | 0111 | Minimum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0023LC0111_minimum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0023.md) |
| E0024 | 0112 | Path Sum | DFS / Recursion | [Python](../daily/easy/E0024LC0112_path-sum.py) | [Docs](../daily/easy/E0024.md) |
| E0031 | 0144 | Binary Tree Preorder Traversal | DFS / Recursion | [Python](../daily/easy/E0031LC0144_binary-tree-preorder-traversal.py) | [Docs](../daily/easy/E0031.md) |
| E0032 | 0145 | Binary Tree Postorder Traversal | DFS / Recursion | [Python](../daily/easy/E0032LC0145_binary-tree-postorder-traversal.py) | [Docs](../daily/easy/E0032.md) |

**Revision check:** why does Minimum Depth need special handling for a node with one

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
