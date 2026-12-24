# Dynamic programming

Reuse answers to smaller problems, keeping only the values still needed.

Split a problem into smaller problems whose answers are reused. Store the answers, or
keep only the ones still needed.

**Use it when** the answer for size `n` is built from answers for smaller sizes, and the
same smaller answers are needed many times.

**Shape: rolling values.** When the recurrence needs only the last one or two results,
keep two variables instead of a table.

```python
a, b = 1, 1
for _ in range(n):
    a, b = b, a + b
return a
```

**Complexity:** depends on the recurrence. Rolling variables give O(n) time and O(1)
space for Climbing Stairs.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0014 | 0070 | Climbing Stairs | Dynamic Programming | [Python](../daily/easy/E0014LC0070_climbing-stairs.py) | [Docs](../daily/easy/E0014.md) |
| E0025 | 0118 | Pascal's Triangle | Dynamic Programming | [Python](../daily/easy/E0025LC0118_pascals-triangle.py) | [Docs](../daily/easy/E0025.md) |
| E0026 | 0119 | Pascal's Triangle II | Dynamic Programming / Space Optimization | [Python](../daily/easy/E0026LC0119_pascals-triangle-ii.py) | [Docs](../daily/easy/E0026.md) |

**Revision check:** write the recurrence for Climbing Stairs from memory, and say which

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
