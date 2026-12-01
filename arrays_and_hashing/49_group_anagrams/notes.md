# 49. Group Anagrams

Given an array of strings `strs`, group the anagrams together. You can return the answer in any order. Strings consist of lowercase English letters.

## Best approach - character count as the key (`best.py`)

Anagrams have the same letter counts. Use the 26-count array (as in 242) as a **dict key**, so all anagrams land in the same group.

```python
words_map = defaultdict(list)
for word in strs:
    counts = [0] * 26
    for c in word:
        counts[ord(c) - ord('a')] += 1
    words_map[tuple(counts)].append(word)      # list isn't hashable → tuple
return list(words_map.values())
```

- Time **O(m · n)**: m = number of strings, n = longest string (plus O(26) per string to build the key)
- Space **O(m · n)**: the map holds every string

Example: `["eat","tea","tan","ate","nat","bat"]`
- `eat`, `tea`, `ate` → key with a=1, e=1, t=1 → one group
- `tan`, `nat` → a=1, n=1, t=1 → one group
- `bat` → its own group → `[["eat","tea","ate"], ["tan","nat"], ["bat"]]`

## Comparison

| Approach | Key | Time | Space |
|---|---|---|---|
| Sorting | `"".join(sorted(word))`, e.g. `"aet"` | O(m · n log n) | O(m · n) |
| **Count array** | `tuple(counts)` of 26 ints | **O(m · n)** | O(m · n) |

## Q&A

**Why `tuple(counts)` and not `counts`?**
Dict keys must be hashable, i.e. immutable. A list can change, so it can't be a key; a tuple can.

**Why `defaultdict(list)`?**
A missing key automatically starts as `[]`, so you can `append` without checking `if key not in map` first.

**Is the sorting key worse in practice?**
Only asymptotically. For short words (LeetCode: n ≤ 100) `sorted(word)` runs in C and is often just as fast. It's also shorter and works for any characters. The count key wins when strings are long.

**What if the input isn't only `a–z`?**
The 26-slot array no longer works. Use a sorted string or `frozenset(Counter(word).items())` as the key.

## Conclusions

- "Group items that are equivalent" → **hash map from a canonical key to the group**.
- For anagrams the canonical key is either the **letter counts** (O(n)) or the **sorted string** (O(n log n)).
- Dict keys must be immutable → convert lists to tuples.
