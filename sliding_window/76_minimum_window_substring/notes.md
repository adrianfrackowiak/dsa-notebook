# 76. Minimum Window Substring

Given two strings `s` and `t`, return the minimum window substring of `s` such that every character in `t` (including duplicates) is included in the window. If there is no such substring, return the empty string `""`.

## Best approach - sliding window + one counter + `missing` (`best.py`)

- `t_map[c]` = how many more `c` the window still **needs**. Negative = surplus (a char not in `t`, or extra copies).
- `missing` = total number of characters still needed (with duplicates). The window is valid when `missing == 0`.

Grow `r` until the window is valid, then shrink `l` as far as possible while it stays valid, recording the smallest window.

```python
from collections import Counter

t_map = Counter(t)
missing = len(t)
l = 0
best_l = 0
best_len = len(s) + 1

for r, c in enumerate(s):
    if t_map[c] > 0:
        missing -= 1
    t_map[c] -= 1

    while missing == 0:
        if r - l + 1 < best_len:
            best_l, best_len = l, r - l + 1
        t_map[s[l]] += 1
        if t_map[s[l]] > 0:
            missing += 1
        l += 1

return '' if best_len == len(s) + 1 else s[best_l:best_l + best_len]
```

- Time **O(|s| + |t|)**: building the counter + each char of `s` enters and leaves the window at most once
- Space **O(m)**: m = number of distinct characters

Example: `s = "ADOBECODEBANC"`, `t = "ABC"`
- `r=5`: `"ADOBEC"` contains A, B, C → valid, best = 6; dropping `A` breaks it
- `r=10`: `"DOBECODEBA"` → valid again; shrink to `"CODEBA"` (6, not better); dropping `C` breaks it
- `r=12`: `"ODEBANC"` → valid; shrink to `"BANC"` → best = **4**; dropping `B` breaks it → answer **`"BANC"`**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | check every substring against the counts of `t` | O(n² · m) | O(m) |
| Two maps + `have`/`need` (NeetCode) | `countT` and `window` maps, count chars whose need is met | O(\|s\| + \|t\|) | O(m) |
| **One map + `missing`** | one counter of what's still needed | **O(\|s\| + \|t\|)** | O(m) |

## Q&A

**Why only `missing -= 1` when `t_map[c] > 0`?**
Only a character that's still needed brings the window closer to valid. An extra `A` (or a char not in `t`) just makes `t_map[c]` more negative, a surplus that doesn't count.

**Why only `missing += 1` when `t_map[s[l]] > 0` after the increment?**
Removing a surplus char (count goes from −1 to 0) costs nothing. Only when the count goes above 0 is a needed character really gone.

**Why record the answer *before* moving `l`?**
Inside the `while`, the current window `[l, r]` is valid. After removing `s[l]` it might not be, so the window is checked first, then shrunk.

**Why store `best_l` and `best_len` instead of the substring?**
Slicing `s[l:r + 1]` each time a better window is found costs O(n) per copy. Storing two ints is O(1); slice once at the end.

**Why `best_len = len(s) + 1`?**
It works as "infinity": no window can be longer than `s`, so if it's unchanged at the end, no valid window was found → `""`.

## Conclusions

- "Shortest window that contains X" → **sliding window**: grow `r` until valid, then shrink `l` while still valid.
- Compare with problems 3 and 424, which search for the *longest* window: there you shrink while the window is **invalid**; here you shrink while it's **valid**.
- Track "how much is still missing" in one number to check validity in O(1) instead of comparing whole maps.
