# Newton's method

Improve an estimate with a formula that approaches the root.

Improve an estimate with a formula that gets closer to the answer each step.

## How the pattern works

Newton's method improves an estimate with a formula that moves it toward the root of a
function. For a square root of n, the update is `x = (x + n / x) / 2`. Each update uses
the current estimate and the value n, and the estimates approach the root quickly once
they are close.

The walk below starts at 8 and reaches 2.83 for the square root of 8 in four updates.
The estimates are shown rounded to two decimal places. The solution stops when the
square of the estimate is close enough to n.

![Flow of the newton's method pattern](diagrams/newtons-method-pattern.svg)

![Walk of the newton's method pattern](diagrams/newtons-method-pattern-walk.svg)

## Recognise the pattern

**Use it when** you need a square root or another root, and an integer estimate is
enough.

**Shape:** for the integer square root, replace the estimate by the average of the
estimate and `x // estimate`, until the estimate stops decreasing.

```python
current = x
while current > x // current:
    current = (current + x // current) // 2
return current
```

**Complexity:** the number of steps is small. Each step is O(1).

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0013 | 0069 | Sqrt(x) | Binary Search / Newton's Method | [Python](../daily/easy/E0013LC0069_sqrtx.py) | [Docs](../daily/easy/E0013.md) |

**Revision check:** why is the loop condition `current > x // current`?
