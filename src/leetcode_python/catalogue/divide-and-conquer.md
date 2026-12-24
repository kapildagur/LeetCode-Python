# Divide and conquer

Split the input in two, solve each half, and join the results.

Split the input in two, solve each half, and join the results.

## How the pattern works

Divide and conquer splits the input into parts, solves each part with the same method,
and joins the answers. Each call works on a smaller part, so the recursion ends. The
split has to be balanced for the cost to stay low: halving the input keeps the depth at
about log2(n).

The walk below builds a balanced tree from a sorted array. The middle value becomes the
root, and the left part and the right part are built the same way.

![Flow of the divide and conquer pattern](diagrams/divide-and-conquer-pattern.svg)

![Walk of the divide and conquer pattern](diagrams/divide-and-conquer-pattern-walk.svg)

## Recognise the pattern

**Use it when** the two halves can be solved the same way, and joining them is cheap.

**Shape:** pick the middle, then build each half from its own range.

```python
def build(left, right):
    if left > right:
        return None
    mid = left + (right - left) // 2
    return TreeNode(nums[mid], build(left, mid - 1), build(mid + 1, right))
```

**Complexity:** O(n) time for building a tree with n nodes.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0021 | 0108 | Convert Sorted Array to Binary Search Tree | Divide and Conquer | [Python](../daily/easy/E0021LC0108_convert-sorted-array-to-binary-search-tree.py) | [Docs](../daily/easy/E0021.md) |

**Revision check:** why does choosing the middle keep the tree balanced?
