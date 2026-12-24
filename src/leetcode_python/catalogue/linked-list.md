# Linked list

Nodes that point to the next one, walked and relinked with a few pointers.

Nodes that point to the next node. A value is reached only by walking from the head.

**Use it when** you insert or delete nodes, or walk the list once with a few pointers.

**Common moves:** keep a `curr` pointer, relink `curr.next`, use a dummy head to build a
result.

**Complexity:** access by position is O(n). Relinking is O(1) once the node is found.

## Easy

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0006 | 0021 | Merge Two Sorted Lists | Two Pointers / Linked List | [Python](../daily/easy/E0006LC0021_merge-two-sorted-lists.py) | [Docs](../daily/easy/E0006.md) |
| E0015 | 0083 | Remove Duplicates from Sorted List | Linked List | [Python](../daily/easy/E0015LC0083_remove-duplicates-from-sorted-list.py) | [Docs](../daily/easy/E0015.md) |
| E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| E0033 | 0160 | Intersection of Two Linked Lists | Two Pointers | [Python](../daily/easy/E0033LC0160_intersection-of-two-linked-lists.py) | [Docs](../daily/easy/E0033.md) |

**Revision check:** why does Remove Duplicates relink instead of copying values?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
