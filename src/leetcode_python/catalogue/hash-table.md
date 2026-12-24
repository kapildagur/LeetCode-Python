# Hash table

A dictionary that answers "have I seen this key?" in O(1) on average.

A dictionary that answers "have I seen this key?" in O(1) on average.

## How the pattern works

A hash table maps a key to a value, and a lookup takes O(1) on average. Each key is
hashed to a bucket, so the question "have I seen this value?" is answered without a
scan. Python's `dict` and `set` are hash tables. Keys must be hashable, which for
Python means immutable values such as numbers and strings.

The problems in this group store what they have seen as they go, so a partner is found
with one lookup. The walk below does this for two sum.

![Flow of the hash table pattern](diagrams/hash-table-pattern.svg)

![Walk of the hash table pattern](diagrams/hash-table-pattern-walk.svg)

## Recognise the pattern

**Use it when** you must look up values by key, and a list scan would be too slow.

**Shape:** store `value -> index` as you read, and check the complement before you
store.

**Complexity:** O(1) average lookup and insert. O(n) space.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0001 | 0001 | Two Sum | Complement Lookup / Hash Map | [Python](../daily/easy/E0001LC0001_two-sum.py) | [Docs](../daily/easy/E0001.md) |
| 2 | E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

**Revision check:** why must the lookup come before the insert in Two Sum?

## Subscription

| Index | ID | LC ID | Problem | Solution |
| ---: | --- | ---: | --- | --- |
| 1 | S0003 | 0170 | Two Sum III - Data Structure Design | [Python](../daily/easy/S0003LC0170_two-sum-iii-data-structure-design.py) |
