# Boyer-Moore majority vote

Cancel different values against each other; the majority survives.

Keep one candidate and a count. Equal values add to the count, different values subtract
from it. The majority element survives every cancellation.

## How the pattern works

Boyer-Moore voting finds a majority value, one that appears more than n / 2 times, in one
pass and O(1) extra space. The pass keeps a candidate and a count. A value equal to the
candidate adds one to the count. A different value takes one away. When the count
reaches 0, the next value becomes the candidate.

Pairs of different values cancel, and a majority value cannot be cancelled out by them.
The walk below keeps the candidate and count in a map on the side, and it reads the
array once.

![Flow of the boyer-moore majority vote pattern](diagrams/boyer-moore-majority-vote-pattern.svg)

![Walk of the boyer-moore majority vote pattern](diagrams/boyer-moore-majority-vote-pattern-walk.svg)

## Recognise the pattern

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

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0035 | 0169 | Majority Element | Boyer–Moore Voting | [Python](../daily/easy/E0035LC0169_majority-element.py) | [Docs](../daily/easy/E0035.md) |

**Revision check:** why does a value that is not the majority never survive?
