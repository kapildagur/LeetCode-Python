# Breadth-first search

Visit a tree level by level, building each level from the one above.

Visit a tree level by level, with a queue. Each pass reads one whole level and builds
the next one from its children.

**Use it when** the question is about levels, or the shortest distance in edges.

**Shape:** keep the current level as a list, and build the next level from it.

```python
depth = 0
level = [root] if root else []
while level:
    depth += 1
    level = [c for n in level for c in (n.left, n.right) if c]
return depth
```

**Complexity:** O(n) time. The level list holds at most one level at a time.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0020 | 0104 | Maximum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0020LC0104_maximum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0020.md) |

**Revision check:** what does one pass of the loop add to `level`?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
