# Floyd's cycle detection

Two pointers at different speeds meet inside a cycle.

Two pointers move along a sequence at different speeds. If the sequence has a cycle, the
fast pointer meets the slow one inside the cycle.

## How the pattern works

Two pointers move along one sequence at different speeds. The slow pointer takes one
step each round, and the fast pointer takes two. Without a cycle, the fast pointer
reaches the end first and the search stops. With a cycle, the fast pointer goes round
the cycle and gains one node on the slow pointer each round, so the two must meet.

The walk below runs the search on a list whose last node points back to node 2. The
pointers meet on -4 after three rounds.

![Flow of the floyd's cycle detection pattern](diagrams/floyds-cycle-detection-pattern.svg)

![Walk of the floyd's cycle detection pattern](diagrams/floyds-cycle-detection-pattern-walk.svg)

## Recognise the pattern

**Use it when** the question is whether a walk repeats, for example a linked list or a
sequence defined by a function of the previous value. Use it to find the start of the
cycle as well.

**Shape:** `slow` moves one step, `fast` moves two. Stop when they meet, or when `fast`
reaches the end.

```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True
return False
```

**Complexity:** O(n) time and O(1) space for a linked list.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| 2 | E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

**Revision check:** why must `fast` move two steps and `slow` one?
