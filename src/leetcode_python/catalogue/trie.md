# Trie

A tree of characters that shares prefixes between words.

A tree of characters that shares prefixes between words.

## How the pattern works

A trie stores strings one character per node. Words that share a prefix share the path to
it, so `car` and `cat` share the nodes for `c` and `a`. A lookup follows one character at
a time, so it costs the length of the word and not the size of the set. A marked end
distinguishes a whole word from a prefix of another word.

The walk below builds a trie of three words and then looks up the prefix `ca`.

![Flow of the trie pattern](diagrams/trie-pattern.svg)

![Walk of the trie pattern](diagrams/trie-pattern-walk.svg)

## Recognise the pattern

**Use it when** many words are stored and you search by prefix.

No problem in this repository uses a trie. LeetCode tags E0004 with trie, but the
solution compares the strings directly, so it is listed under array and string.

## Easy

| Index | ID | LC ID | Problem | Solution |
| ---: | --- | ---: | --- | --- |

No problem in this repository uses this topic.
