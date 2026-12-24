# Fast and slow pointers

Two pointers walk the same sequence at different speeds. The sequence is usually a
linked list, but it can be any rule of the form "from this value, go to the next one",
such as an array used as a function or a digit transformation.

This page restates each problem in plain words, so you can read the whole group before
you solve any of it. It gives no approach. Solve first, then open the write-up.

## How the pattern works

The slow pointer moves one node at a time and the fast pointer moves two. When the fast
pointer reaches the end, the slow pointer has covered half the distance, so it stands
at the middle. The same two moves find a cycle, as the Floyd pattern shows.

The walk below finds the middle of a five-node list. slow ends on 3, which is the
middle, after the fast pointer runs off the end.

![Flow of the fast and slow pointers pattern](diagrams/fast-and-slow-pointers-pattern.svg)

![Walk of the fast and slow pointers pattern](diagrams/fast-and-slow-pointers-pattern-walk.svg)

## Recognise the pattern

- The input is a linked list and the question is about its middle, its end, or a loop.
- Following "next" from some start may never stop.
- The problem asks for O(1) extra space where a hash set would be the obvious answer.
- A value maps to another value (`i` to `nums[i]`, or a number to its digit-square
  sum), so the sequence is a linked list that was never drawn.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0030 | 0141 | Linked List Cycle | Floyd's Cycle Detection | [Python](../daily/easy/E0030LC0141_linked-list-cycle.py) | [Docs](../daily/easy/E0030.md) |
| 2 | E0039 | 0202 | Happy Number | Fast and Slow Pointers / Floyd's Cycle Detection | [Python](../daily/easy/E0039LC0202_happy-number.py) | [Docs](../daily/easy/E0039.md) |

## 1. LC 141, Linked List Cycle

**Statement.** Given the head of a linked list, return `true` if some node can be
reached again by following `next`, otherwise return `false`.

**Example.** `[3, 2, 0, -4]` where the last node points back to the node holding `2`
returns `true`. `[1, 2]` with no back pointer returns `false`.

**Watch for.** The function never receives `pos`. The problem statement uses `pos` only
to describe how the test list was built. The list may also be empty.

## 2. LC 202, Happy Number

**Statement.** Replace a positive integer by the sum of the squares of its digits and
repeat. The number is happy if the process reaches `1`. Otherwise it loops forever in
a cycle that does not contain `1`. Return `true` if `n` is happy.

**Example.** `19` becomes `82`, then `68`, then `100`, then `1`, so it returns `true`.
`2` never reaches `1`, so it returns `false`.

**Watch for.** There is no linked list in the input. The sequence of values is the
list, and "does it loop" is the question. The input goes up to `2^31 - 1`, but the
sequence stays small after the first step.
