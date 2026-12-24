# Dynamic programming

Reuse answers to smaller problems, keeping only the values still needed.

Split a problem into smaller problems whose answers are reused. Store the answers, or
keep only the ones still needed.

## How the pattern works

Dynamic programming applies when the same smaller answer is needed many times, and when
the answer for a larger input is built from answers for smaller inputs. Each smaller
answer is computed once and stored. Larger answers read the stored values, so no work is
repeated.

Climbing stairs shows the form. The ways to reach step `i` equal the ways to reach step
`i - 1` plus the ways to reach step `i - 2`. The walk below fills the table from the
bottom up for n = 5. When only the last two values are read, the table can shrink to
two variables, which is the space-optimized form.

![Flow of the dynamic programming pattern](diagrams/dynamic-programming-pattern.svg)

![Walk of the dynamic programming pattern](diagrams/dynamic-programming-pattern-walk.svg)

## Recognise the pattern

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

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0014 | 0070 | Climbing Stairs | Dynamic Programming | [Python](../daily/easy/E0014LC0070_climbing-stairs.py) | [Docs](../daily/easy/E0014.md) |
| 2 | E0025 | 0118 | Pascal's Triangle | Dynamic Programming | [Python](../daily/easy/E0025LC0118_pascals-triangle.py) | [Docs](../daily/easy/E0025.md) |
| 3 | E0026 | 0119 | Pascal's Triangle II | Dynamic Programming / Space Optimization | [Python](../daily/easy/E0026LC0119_pascals-triangle-ii.py) | [Docs](../daily/easy/E0026.md) |

**Revision check:** write the recurrence for Climbing Stairs from memory, and say which
