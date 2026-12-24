# Newton's method

Improve an estimate with a formula that approaches the root.

Improve an estimate with a formula that gets closer to the answer each step.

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

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0013 | 0069 | Sqrt(x) | Binary Search / Newton's Method | [Python](../daily/easy/E0013LC0069_sqrtx.py) | [Docs](../daily/easy/E0013.md) |

**Revision check:** why is the loop condition `current > x // current`?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
