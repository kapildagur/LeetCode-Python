# Breadth-first search

Visit a tree level by level, building each level from the one above.

Visit a tree level by level, with a queue. Each pass reads one whole level and builds
the next one from its children.

## How the pattern works

Breadth-first search visits a tree one level at a time. It keeps a queue of the nodes
waiting to be visited. The node at the front is visited, and its children join the back
of the queue. Every node of one level is queued before any node of the next level, so
the order the queue produces is the level order.

The walk below shows the queue after each visit on the tree `[3, 9, 20, null, null, 15,
7]`. The queue is the frontier of the search, so its length is the widest level seen so
far.

![Flow of the breadth-first search pattern](diagrams/breadth-first-search-pattern.svg)

![Walk of the breadth-first search pattern](diagrams/breadth-first-search-pattern-walk.svg)

## Recognise the pattern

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

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0020 | 0104 | Maximum Depth of Binary Tree | DFS / Recursion | [Python](../daily/easy/E0020LC0104_maximum-depth-of-binary-tree.py) | [Docs](../daily/easy/E0020.md) |

**Revision check:** what does one pass of the loop add to `level`?
