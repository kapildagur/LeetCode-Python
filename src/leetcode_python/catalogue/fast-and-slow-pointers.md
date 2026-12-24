# Fast and slow pointers

Two pointers walk the same sequence at different speeds. The sequence is usually a
linked list, but it can be any rule of the form "from this value, go to the next one",
such as an array used as a function or a digit transformation.

This page restates each problem in plain words, so you can read the whole group before
you solve any of it. It gives no approach. Solve first, then open the write-up.

## Recognise the pattern

- The input is a linked list and the question is about its middle, its end, or a loop.
- Following "next" from some start may never stop.
- The problem asks for O(1) extra space where a hash set would be the obvious answer.
- A value maps to another value (`i` to `nums[i]`, or a number to its digit-square
  sum), so the sequence is a linked list that was never drawn.

## Problems in this group

| Order | LC | Title | Difficulty | Status |
| ---: | ---: | --- | --- | --- |
| 1 | 876 | Middle of the Linked List | Easy | Not solved |
| 2 | 141 | Linked List Cycle | Easy | Solved (`E0030`) |
| 3 | 142 | Linked List Cycle II | Medium | Not solved |
| 4 | 202 | Happy Number | Easy | Solved (`E0039`) |
| 5 | 287 | Find the Duplicate Number | Medium | Not solved |
| 6 | 2095 | Delete the Middle Node of a Linked List | Medium | Not solved |
| 7 | 234 | Palindrome Linked List | Easy | Not solved |
| 8 | 143 | Reorder List | Medium | Not solved |
| 9 | 19 | Remove Nth Node From End of List | Medium | Solved (`M0013`) |

## 1. LC 876, Middle of the Linked List

**Statement.** Given the head of a singly linked list, return the middle node. If the
list has two middle nodes, return the second one.

**Example.** `[1, 2, 3, 4, 5]` returns the node holding `3`, and the caller sees the
list `[3, 4, 5]`. `[1, 2, 3, 4, 5, 6]` returns the node holding `4`, seen as
`[4, 5, 6]`.

**Watch for.** You return a node, not a value. For an even length the answer is the
second of the two middles, not the first.

## 2. LC 141, Linked List Cycle

**Statement.** Given the head of a linked list, return `true` if some node can be
reached again by following `next`, otherwise return `false`.

**Example.** `[3, 2, 0, -4]` where the last node points back to the node holding `2`
returns `true`. `[1, 2]` with no back pointer returns `false`.

**Watch for.** The function never receives `pos`. The problem statement uses `pos` only
to describe how the test list was built. The list may also be empty.

## 3. LC 142, Linked List Cycle II

**Statement.** Given the head of a linked list, return the node where the cycle begins,
or `null` if there is no cycle. Do not modify the list.

**Example.** `[3, 2, 0, -4]` with the last node pointing to index 1 returns the node
holding `2`. `[1]` with no cycle returns `null`.

**Watch for.** You return the node where the loop starts, which is not necessarily the
node where two pointers first meet. Detecting a cycle, as in LC 141, is not enough.

## 4. LC 202, Happy Number

**Statement.** Replace a positive integer by the sum of the squares of its digits and
repeat. The number is happy if the process reaches `1`. Otherwise it loops forever in
a cycle that does not contain `1`. Return `true` if `n` is happy.

**Example.** `19` becomes `82`, then `68`, then `100`, then `1`, so it returns `true`.
`2` never reaches `1`, so it returns `false`.

**Watch for.** There is no linked list in the input. The sequence of values is the
list, and "does it loop" is the question. The input goes up to `2^31 - 1`, but the
sequence stays small after the first step.

## 5. LC 287, Find the Duplicate Number

**Statement.** The array `nums` holds `n + 1` integers, each in the range `1` to `n`.
Exactly one value is repeated, possibly more than twice. Return it without modifying
the array and with O(1) extra space.

**Example.** `[1, 3, 4, 2, 2]` returns `2`. `[3, 1, 3, 4, 2]` returns `3`.

**Watch for.** The repeated value can appear many times, so counting pairs is wrong.
Sorting changes the array, which the problem forbids. Think of each index as pointing
to the index `nums[i]`.

## 6. LC 2095, Delete the Middle Node of a Linked List

**Statement.** Delete the node at index `floor(n / 2)`, counting from `0`, where `n` is
the list length. Return the head of the changed list.

**Example.** `[1, 3, 4, 7, 1, 2, 6]` becomes `[1, 3, 4, 1, 2, 6]`. `[1, 2, 3, 4]`
becomes `[1, 2, 4]`. `[2, 1]` becomes `[2]`.

**Watch for.** A list with one node loses its only node, so the result is empty. To
delete a node you need the node before it, not the node itself.

## 7. LC 234, Palindrome Linked List

**Statement.** Return `true` if the values of a singly linked list read the same
forwards and backwards. The follow-up asks for O(n) time and O(1) extra space.

**Example.** `[1, 2, 2, 1]` returns `true`. `[1, 2]` returns `false`.

**Watch for.** Copying the values into an array is a valid answer to the basic problem
and fails only the follow-up. A singly linked list cannot be walked backwards.

## 8. LC 143, Reorder List

**Statement.** Reorder the list `L0, L1, ..., Ln` into `L0, Ln, L1, Ln-1, L2, ...`
by changing links only. Do not change node values.

**Example.** `[1, 2, 3, 4]` becomes `[1, 4, 2, 3]`. `[1, 2, 3, 4, 5]` becomes
`[1, 5, 2, 4, 3]`.

**Watch for.** The function returns nothing, because it edits the list in place. The
result takes one node from the front, then one from the back, and so on.

## 9. LC 19, Remove Nth Node From End of List

**Statement.** Remove the `n`-th node counting from the end of the list and return the
head.

**Example.** `[1, 2, 3, 4, 5]` with `n = 2` becomes `[1, 2, 3, 5]`. `[1]` with `n = 1`
becomes `[]`.

**Watch for.** The count starts at `1` from the end, so `n = 1` removes the last node.
The head itself can be the node removed.
