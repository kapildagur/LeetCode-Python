# Two pointers

Two indexes move through one sequence, from the ends or in the same direction.

Two indexes or pointers move through one sequence. They can start at opposite ends, or
both start at the beginning and move in the same direction.

**Use it when** the input is sorted or ordered, the answer depends on pairs of
positions, or you need to change a list in place with O(1) extra memory.

## Shapes

- Opposite ends: `left` starts at the first index, `right` at the last. Move the pointer
  whose value makes the current pair move toward the target. Palindrome checks use this.
- Same direction, write index: `slow` marks where the next kept value goes, and `fast`
  scans ahead. Removing duplicates and removing a value use this.
- Merging: one pointer per sorted input. Take the smaller value and advance its pointer.

```python
left, right = 0, len(s) - 1
while left < right:
    # compare s[left] and s[right], then move one pointer inward
    left += 1
    right -= 1
```

**Complexity:** usually O(n) time and O(1) extra space.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0007 | 0026 | Remove Duplicates from Sorted Array | Two Pointers | [Python](../daily/easy/E0007LC0026_remove-duplicates-from-sorted-array.py) | [Docs](../daily/easy/E0007.md) |
| E0008 | 0027 | Remove Element | Two Pointers / In-Place | [Python](../daily/easy/E0008LC0027_remove-element.py) | [Docs](../daily/easy/E0008.md) |
| E0016 | 0088 | Merge Sorted Array | Two Pointers / In-Place | [Python](../daily/easy/E0016LC0088_merge-sorted-array.py) | [Docs](../daily/easy/E0016.md) |
| E0028 | 0125 | Valid Palindrome | Two Pointers | [Python](../daily/easy/E0028LC0125_valid-palindrome.py) | [Docs](../daily/easy/E0028.md) |
| E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| E0033 | 0160 | Intersection of Two Linked Lists | Two Pointers | [Python](../daily/easy/E0033LC0160_intersection-of-two-linked-lists.py) | [Docs](../daily/easy/E0033.md) |
| E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

**Revision check:** can you say which pointer moves and why, for each shape above?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
