# Divide and conquer

Split the input in two, solve each half, and join the results.

Split the input in two, solve each half, and join the results.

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

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0021 | 0108 | Convert Sorted Array to Binary Search Tree | Divide and Conquer | [Python](../daily/easy/E0021LC0108_convert-sorted-array-to-binary-search-tree.py) | [Docs](../daily/easy/E0021.md) |

**Revision check:** why does choosing the middle keep the tree balanced?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
