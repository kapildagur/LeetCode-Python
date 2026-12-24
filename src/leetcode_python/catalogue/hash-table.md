# Hash table

A dictionary that answers "have I seen this key?" in O(1) on average.

A dictionary that answers "have I seen this key?" in O(1) on average.

**Use it when** you must look up values by key, and a list scan would be too slow.

**Shape:** store `value -> index` as you read, and check the complement before you
store.

**Complexity:** O(1) average lookup and insert. O(n) space.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0001 | 0001 | Two Sum | Complement Lookup / Hash Map | [Python](../daily/easy/E0001LC0001_two-sum.py) | [Docs](../daily/easy/E0001.md) |
| E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

**Revision check:** why must the lookup come before the insert in Two Sum?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
