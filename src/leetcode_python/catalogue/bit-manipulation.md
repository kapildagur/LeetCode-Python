# Bit manipulation

Use the bits of an integer: XOR cancels pairs, and n & (n - 1) clears a bit.

Work on the bits of an integer with `&`, `|`, `^`, `<<` and `>>`.

## How the pattern works

Bit manipulation works on the binary form of an integer with bitwise operators. Three
facts cover most problems. XOR of a value with itself is 0, and XOR with 0 keeps the
value, so XOR cancels pairs. The expression `n & (n - 1)` clears the lowest set bit.
The expression `n & -n` isolates the lowest set bit.

The walk below counts the set bits of 12 by clearing the lowest bit at each step. The
loop runs once for each set bit, so its cost depends on the number of ones.

![Flow of the bit manipulation pattern](diagrams/bit-manipulation-pattern.svg)

![Walk of the bit manipulation pattern](diagrams/bit-manipulation-pattern-walk.svg)

## Recognise the pattern

**Use it when** the input is an integer and you need its bits, a parity, or a value that
cancels out in pairs.

## Shapes

- XOR cancels equal values: `a ^ a == 0` and `a ^ 0 == a`. Use it to find the value that
  appears once.
- `n & (n - 1)` clears the lowest set bit. Repeat it to count set bits.
- Shift and or: move each bit of `n` into a result, from the low end to the high end.

```python
count = 0
while n:
    n &= n - 1
    count += 1
```

**Complexity:** O(number of bits) for most of these, with O(1) space.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0029 | 0136 | Single Number | Bit Manipulation / XOR | [Python](../daily/easy/E0029LC0136_single-number.py) | [Docs](../daily/easy/E0029.md) |
| 2 | E0037 | 0190 | Reverse Bits | Bit Manipulation | [Python](../daily/easy/E0037LC0190_reverse-bits.py) | [Docs](../daily/easy/E0037.md) |
| 3 | E0038 | 0191 | Number of 1 Bits | Bit Manipulation / Brian Kernighan's Algorithm | [Python](../daily/easy/E0038LC0191_number-of-1-bits.py) | [Docs](../daily/easy/E0038.md) |

**Revision check:** why does XOR of a value with itself give zero?
