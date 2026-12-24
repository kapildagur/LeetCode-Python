# Binary search

Halve a sorted range until the first value that satisfies a condition is found.

Halve the search range until the answer is found or the range is empty. The range must
be sorted, or the answer must be monotonic.

**Use it when** the input is sorted, or the question is "the first value that satisfies
a condition".

**Shape: lower bound.** Keep `low` and `high` as a half-open range `[low, high)`. The
loop ends when `low == high`, and `low` is the answer.

```python
low, high = 0, len(nums)
while low < high:
    mid = (low + high) // 2
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid
return low
```

**Complexity:** O(log n) time, O(1) space.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0010 | 0035 | Search Insert Position | Binary Search | [Python](../daily/easy/E0010LC0035_search-insert-position.py) | [Docs](../daily/easy/E0010.md) |

**Revision check:** why is `high = mid` (not `mid - 1`) correct for a half-open range?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
