# String

A sequence of characters, handled with the array moves and character tests.

A sequence of characters. Most string problems reduce to the array moves above, plus
character tests such as `isalnum` and `isspace`.

## How the pattern works

A string is a sequence of characters. Python strings are immutable, so a change in place
starts from a list of characters. Most string problems read the text by index, compare
characters from both ends, or match a pattern against the text.

The walk below reverses `hello` with two pointers that swap characters and move inward.

![Flow of the string pattern](diagrams/string-pattern.svg)

![Walk of the string pattern](diagrams/string-pattern-walk.svg)

## Recognise the pattern

**Use it when** the input is text, and the question is about characters, words or
matches.

**Common moves:** scan from either end, skip characters that do not matter, compare
against a prefix.

## Easy

| Index | ID | LC ID | Problem | Pattern / Topic | Solution | Documentation |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | E0003 | 0013 | Roman to Integer | Greedy / Reverse Traversal | [Python](../daily/easy/E0003LC0013_roman-to-integer.py) | [Docs](../daily/easy/E0003.md) |
| 2 | E0004 | 0014 | Longest Common Prefix | Vertical Scanning | [Python](../daily/easy/E0004LC0014_longest-common-prefix.py) | [Docs](../daily/easy/E0004.md) |
| 3 | E0005 | 0020 | Valid Parentheses | Stack / Hash Map | [Python](../daily/easy/E0005LC0020_valid-parentheses.py) | [Docs](../daily/easy/E0005.md) |
| 4 | E0009 | 0028 | Find the Index of the First Occurrence in a String | String Matching / Prefix Function (KMP) | [Python](../daily/easy/E0009LC0028_find-the-index-of-the-first-occurrence-in-a-string.py) | [Docs](../daily/easy/E0009.md) |
| 5 | E0011 | 0058 | Length of Last Word | Reverse Traversal / Two Pointers | [Python](../daily/easy/E0011LC0058_length-of-last-word.py) | [Docs](../daily/easy/E0011.md) |
| 6 | E0028 | 0125 | Valid Palindrome | Two Pointers | [Python](../daily/easy/E0028LC0125_valid-palindrome.py) | [Docs](../daily/easy/E0028.md) |
| 7 | E0034 | 0168 | Excel Sheet Column Title | Math / Base Conversion | [Python](../daily/easy/E0034LC0168_excel-sheet-column-title.py) | [Docs](../daily/easy/E0034.md) |
| 8 | E0036 | 0171 | Excel Sheet Column Number | Math / Base Conversion | [Python](../daily/easy/E0036LC0171_excel-sheet-column-number.py) | [Docs](../daily/easy/E0036.md) |

**Revision check:** why does Length of Last Word read from the right?

## Subscription

| Index | ID | LC ID | Problem | Solution |
| ---: | --- | ---: | --- | --- |
| 1 | S0001 | 0159 | Read N Characters Given Read4 | [Python](../daily/easy/S0001LC0159_read-n-characters-given-read4.py) |
