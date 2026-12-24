# Floyd's cycle detection

Two pointers at different speeds meet inside a cycle.

Two pointers move along a sequence at different speeds. If the sequence has a cycle, the
fast pointer meets the slow one inside the cycle.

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

| Index | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| --- | ---: | --- | --- | --- | --- |
| E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

**Revision check:** why must `fast` move two steps and `slow` one?

## Medium

No problems are published at this level yet.

## Hard

No problems are published at this level yet.
