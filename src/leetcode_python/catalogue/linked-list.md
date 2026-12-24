# Linked list

Nodes that point to the next one, walked and relinked with a few pointers.

Nodes that point to the next node. A value is reached only by walking from the head.

## How the pattern works

A linked list stores each value in a node with a reference to the next node. Reaching
position `k` costs O(k), since the list is read from the head. Inserting or removing a
node costs O(1) once its predecessor is known. A traversal follows `next` from the head
until it reaches None.

The walk below reverses a short list with two pointers. `prev` trails `cur` by one node,
and each node is re-pointed as the walk passes it.

![Flow of the linked list pattern](diagrams/linked-list-pattern.svg)

![Walk of the linked list pattern](diagrams/linked-list-pattern-walk.svg)

## Recognise the pattern

**Use it when** you insert or delete nodes, or walk the list once with a few pointers.

**Common moves:** keep a `curr` pointer, relink `curr.next`, use a dummy head to build a
result.

**Complexity:** access by position is O(n). Relinking is O(1) once the node is found.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0006 | 0021 | Merge Two Sorted Lists | Two Pointers / Linked List | [Python](../daily/easy/E0006LC0021_merge-two-sorted-lists.py) | [Docs](../daily/easy/E0006.md) |
| 2 | E0015 | 0083 | Remove Duplicates from Sorted List | Linked List | [Python](../daily/easy/E0015LC0083_remove-duplicates-from-sorted-list.py) | [Docs](../daily/easy/E0015.md) |
| 3 | E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| 4 | E0033 | 0160 | Intersection of Two Linked Lists | Two Pointers | [Python](../daily/easy/E0033LC0160_intersection-of-two-linked-lists.py) | [Docs](../daily/easy/E0033.md) |

**Revision check:** why does Remove Duplicates relink instead of copying values?
