# Stack

A last-in, first-out list for values that wait for a later match.

A last-in, first-out list. The top is the only element you touch.

## How the pattern works

A stack gives last-in, first-out access. A push adds to the top, a pop removes from the
top, and both cost O(1). Many problems need the most recent unmatched item, such as an
opening bracket waiting for its closing bracket.

The walk below checks the brackets in `([])`. Each closing bracket pairs with the top of
the stack, so the stack empties exactly when every bracket has a partner.

![Flow of the stack pattern](diagrams/stack-pattern.svg)

![Walk of the stack pattern](diagrams/stack-pattern-walk.svg)

## Recognise the pattern

**Use it when** each item waits for a later item to match or cancel it.

**Shape:** push an opening item, pop and compare when a closing item arrives.

```python
stack = []
for c in s:
    if c in opening:
        stack.append(c)
    elif not stack or stack.pop() != matching[c]:
        return False
return not stack
```

**Complexity:** O(1) per push or pop. O(n) space in the worst case.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0005 | 0020 | Valid Parentheses | Stack / Hash Map | [Python](../daily/easy/E0005LC0020_valid-parentheses.py) | [Docs](../daily/easy/E0005.md) |
| 2 | E0018 | 0100 | Same Tree | DFS / Stack | [Python](../daily/easy/E0018LC0100_same-tree.py) | [Docs](../daily/easy/E0018.md) |

**Revision check:** why must the stack be empty at the end?
