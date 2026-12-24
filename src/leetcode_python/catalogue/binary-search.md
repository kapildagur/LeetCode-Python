# Binary search

Halve a sorted range until the first value that satisfies a condition is found.

Halve the search range until the answer is found or the range is empty. The range must
be sorted, or the answer must be monotonic.

## How the pattern works

Each step halves a range that is known to hold the answer. The middle index is checked
against the condition, and the half that cannot hold the answer is dropped. The range
shrinks from n to about n / 2, then n / 4, and so on, so the loop runs about log2(n)
times.

The loop depends on one invariant: if the answer exists, it lies between `lo` and `hi`,
inclusive. The walk below searches for 7 in six sorted values. Three checks are enough.

![Flow of the binary search pattern](diagrams/binary-search-pattern.svg)

![Walk of the binary search pattern](diagrams/binary-search-pattern-walk.svg)

## Recognise the pattern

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

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0010 | 0035 | Search Insert Position | Binary Search | [Python](../daily/easy/E0010LC0035_search-insert-position.py) | [Docs](../daily/easy/E0010.md) |

**Revision check:** why is `high = mid` (not `mid - 1`) correct for a half-open range?
