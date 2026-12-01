# 242. Valid Anagram

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise. Both strings consist of lowercase English letters.

## First approach - `Counter` (`counters.py`)

```python
if len(s) != len(t):
    return False
return Counter(s) == Counter(t)
```

Two strings are anagrams exactly when every character appears the same number of times in both. Build both frequency maps and compare them.

- Time **O(n)**: build two counters, then compare them
- Space **O(1)**: at most 26 keys per counter (O(k) for an alphabet of size k)

## Best approach - array of 26 counts (`best.py`)

1. If the lengths differ, return `False` right away.
2. Walk both strings at once: `+1` for each char of `s`, `-1` for each char of `t`, at index `ord(c) - ord('a')`.
3. If every count ends at 0, they are anagrams.

```python
counts = [0] * 26
for i in range(len(s)):
    counts[ord(s[i]) - ord('a')] += 1
    counts[ord(t[i]) - ord('a')] -= 1
for c in counts:
    if c != 0:
        return False
return True
```

- Time **O(n)**: one pass, then a fixed check of 26 counts
- Space **O(1)**: always 26 ints

## Comparison

| | Sorting | `Counter` | Array of 26 |
|---|---|---|---|
| Idea | `sorted(s) == sorted(t)` | two hash maps | one fixed array, +1 / -1 |
| Time | O(n log n) | O(n) | **O(n)** |
| Space | O(1)–O(n)** | O(1)* | **O(1)** |
| Any characters (Unicode)? | yes | yes | no, only `a–z` |

\* bounded by the alphabet size
\** depends on the sorting algorithm (in Python, `sorted()` builds new lists, so O(n))

## Q&A

**Why check the lengths first?**
Strings with different lengths can never be anagrams, so it's an O(1) early exit. The array version also needs equal lengths so it can walk `s` and `t` with the same index.

**Why is one array with +1 / -1 enough?**
Each count ends as (occurrences in `s`) − (occurrences in `t`). Every value is 0 only if both strings use every letter equally often.

**Both are O(n), so why is the array "best"?**
Indexing a list is cheaper than hashing a key. It also uses one structure instead of two and has a guaranteed fixed size. The difference is a constant factor, not a better complexity.

**Follow-up: what if the input has Unicode characters?**
A fixed array of 26 no longer works. Use a hash map (`Counter` / `dict`), which handles any character.

## Conclusions

- "Same characters, same counts?" → **compare frequency counts**.
- If the alphabet is small and known (`a–z`), use a **fixed array indexed by `ord(c) - ord('a')`** instead of a hash map.
- When the alphabet is unknown or large, use a hash map.
