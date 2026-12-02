# 3. Longest Substring Without Repeating Characters

Given a string `s`, find the length of the longest substring without duplicate characters.

## Best approach - sliding window + set (`best.py`)

Keep a window `s[l..r]` with no duplicates, and a set of the characters inside it. Move `r` forward every step. If `s[r]` is already in the window, shrink from the left until it isn't.

```python
l = 0
res = 0
chars_set = set()

for r in range(len(s)):
    while s[r] in chars_set:
        chars_set.remove(s[l])
        l += 1
    chars_set.add(s[r])
    res = max(res, r - l + 1)

return res
```

- Time **O(n)**: every character is added once and removed at most once, so at most 2n operations
- Space **O(min(n, m))**: m = alphabet size; the set never holds more than the distinct characters

Example: `s = "abcabcbb"`
- `r=0..2`: window `"abc"` → length **3**
- `r=3 (a)`: `a` is in the window → remove `a` → window `"bca"`, length 3
- `r=4 (b)`, `r=5 (c)`: same, window slides, length 3
- `r=6 (b)`: remove `a`, then `b` → window `"cb"`, length 2
- `r=7 (b)`: remove `c`, then `b` → window `"b"`, length 1 → answer **3**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | check every substring for duplicates | O(n²)–O(n³) | O(m) |
| **Sliding window + set** | shrink from the left until the duplicate is gone | **O(n)** | O(m) |
| Sliding window + map | store each char's last index, jump `l` past it | O(n) | O(m) |

```python
# map variant: l jumps instead of stepping
last = {}
for r, c in enumerate(s):
    if c in last and last[c] >= l:
        l = last[c] + 1
    last[c] = r
    res = max(res, r - l + 1)
```

## Q&A

**There's a `while` inside a `for`. Why isn't it O(n²)?**
`l` only moves forward and never past `r`. Across the whole run, `l` moves at most n times in total, so the `while` does at most n removals altogether: O(n) + O(n) = O(n).

**Why `while` and not `if`?**
The duplicate isn't always at the left edge. For `"abcb"`, when the second `b` arrives you must remove `a` *and* `b`. One removal isn't enough.

**Why is a set enough? Why not count characters?**
The window never contains duplicates, so each character appears at most once. A set ("is it in the window?") says everything you need.

**What's the pitfall in the map version?**
Without `last[c] >= l`, an old index *before* the window can pull `l` backwards. For `"abba"`, at the last `a` you'd jump to `l = 1`, which brings back the duplicate `b`s. The set version can't make this mistake.

**Why `r - l + 1`?**
Both ends are included in the window, so its length is one more than the difference of the indices.

## Conclusions

- "Longest substring / subarray with property X" → **sliding window**: grow `r` every step, shrink `l` while the window breaks the rule.
- Use a **set** to track what's in the window when each element can appear at most once.
- A pointer that only moves forward gives O(n) even with a nested `while`.
