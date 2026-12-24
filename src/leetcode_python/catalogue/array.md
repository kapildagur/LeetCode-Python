# Array

A sequence of values read by index, with in-place writes and rebuilt results.

A list of values in consecutive memory, read by index in O(1).

## How the pattern works

An array stores its values in consecutive memory, so the value at index `i` is read in
constant time. A change in place writes into the same array and needs no second array.
A rebuilt result uses a second array of the same length. Inserting or deleting in the
middle moves every later value, which costs O(n).

The walk below keeps the non-zero values in place and in order. The read index scans
every cell once, and the write index marks where the next kept value goes.

![Flow of the array pattern](diagrams/array-pattern.svg)

![Walk of the array pattern](diagrams/array-pattern-walk.svg)

## Recognise the pattern

**Use it when** the input is a sequence and you need positions, ranges or in-place
changes.

**Common moves:** read left to right, read right to left, keep a write index, build a
new array from the previous one.

**Complexity:** access by index is O(1). Insert and delete in the middle are O(n).

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0001 | 0001 | Two Sum | Complement Lookup / Hash Map | [Python](../daily/easy/E0001LC0001_two-sum.py) | [Docs](../daily/easy/E0001.md) |
| 2 | E0004 | 0014 | Longest Common Prefix | Vertical Scanning | [Python](../daily/easy/E0004LC0014_longest-common-prefix.py) | [Docs](../daily/easy/E0004.md) |
| 3 | E0007 | 0026 | Remove Duplicates from Sorted Array | Two Pointers | [Python](../daily/easy/E0007LC0026_remove-duplicates-from-sorted-array.py) | [Docs](../daily/easy/E0007.md) |
| 4 | E0008 | 0027 | Remove Element | Two Pointers / In-Place | [Python](../daily/easy/E0008LC0027_remove-element.py) | [Docs](../daily/easy/E0008.md) |
| 5 | E0010 | 0035 | Search Insert Position | Binary Search | [Python](../daily/easy/E0010LC0035_search-insert-position.py) | [Docs](../daily/easy/E0010.md) |
| 6 | E0012 | 0066 | Plus One | Array / Carry Propagation | [Python](../daily/easy/E0012LC0066_plus-one.py) | [Docs](../daily/easy/E0012.md) |
| 7 | E0016 | 0088 | Merge Sorted Array | Two Pointers / In-Place | [Python](../daily/easy/E0016LC0088_merge-sorted-array.py) | [Docs](../daily/easy/E0016.md) |
| 8 | E0021 | 0108 | Convert Sorted Array to Binary Search Tree | Divide and Conquer | [Python](../daily/easy/E0021LC0108_convert-sorted-array-to-binary-search-tree.py) | [Docs](../daily/easy/E0021.md) |
| 9 | E0025 | 0118 | Pascal's Triangle | Dynamic Programming | [Python](../daily/easy/E0025LC0118_pascals-triangle.py) | [Docs](../daily/easy/E0025.md) |
| 10 | E0026 | 0119 | Pascal's Triangle II | Dynamic Programming / Space Optimization | [Python](../daily/easy/E0026LC0119_pascals-triangle-ii.py) | [Docs](../daily/easy/E0026.md) |
| 11 | E0027 | 0121 | Best Time to Buy and Sell Stock | Greedy / One Pass | [Python](../daily/easy/E0027LC0121_best-time-to-buy-and-sell-stock.py) | [Docs](../daily/easy/E0027.md) |
| 12 | E0029 | 0136 | Single Number | Bit Manipulation / XOR | [Python](../daily/easy/E0029LC0136_single-number.py) | [Docs](../daily/easy/E0029.md) |
| 13 | E0035 | 0169 | Majority Element | Boyer–Moore Voting | [Python](../daily/easy/E0035LC0169_majority-element.py) | [Docs](../daily/easy/E0035.md) |

**Revision check:** when does a write index help, and when does it not?

## Subscription

| Index | ID | LC ID | Problem | Solution |
| ---: | --- | ---: | --- | --- |
| 1 | S0002 | 0163 | Missing Ranges | [Python](../daily/easy/S0002LC0163_missing-ranges.py) |
