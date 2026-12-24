# Boyer-Moore majority vote

Cancel different values against each other; the majority survives.

Keep one candidate and a count. Equal values add to the count, different values subtract
from it. The majority element survives every cancellation.

**Use it when** one value occurs more than half of the time, and you need it with O(1)
extra space.

**Shape:** when the count reaches zero, take the next value as the new candidate.

```python
candidate, count = None, 0
for num in nums:
    if count == 0:
        candidate = num
    count += 1 if num == candidate else -1
return candidate
```

**Complexity:** O(n) time, O(1) space. The problem guarantees a majority element.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0035 | 0169 | Majority Element | Boyer–Moore Voting | [Python](../daily/easy/E0035LC0169_majority-element.py) | [Docs](../daily/easy/E0035.md) |

**Revision check:** why does a value that is not the majority never survive?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
