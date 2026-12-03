# 424. Longest Repeating Character Replacement

You are given a string `s` of uppercase English letters and an integer `k`. You can change any character to any other uppercase letter at most `k` times. Return the length of the longest substring containing the same letter you can get.

## Best approach - sliding window + counts + `maxf` (`best.py`)

In a window, keep the most frequent letter and replace all others. The window is valid if:

`window length − count of the most frequent letter ≤ k`

Grow `r` every step; while the window needs more than `k` replacements, shrink from the left.

```python
count = {}
res = 0
l = 0
maxf = 0

for r in range(len(s)):
    count[s[r]] = 1 + count.get(s[r], 0)
    maxf = max(maxf, count[s[r]])

    while (r - l + 1) - maxf > k:
        count[s[l]] -= 1
        l += 1

    res = max(res, r - l + 1)

return res
```

- Time **O(n)**: each character enters the window once and leaves at most once
- Space **O(m)**: m = alphabet size (at most 26 uppercase letters)

Example: `s = "AABABBA"`, `k = 1`
- `r=0..3`: window `"AABA"`, maxf 3 (A), needs 1 replacement → length **4**
- `r=4`: `"AABAB"` needs 2 > 1 → drop `A` → `"ABAB"`, length 4
- `r=5`: `"ABABB"` needs 2 → drop `A` → `"BABB"`, length 4
- `r=6`: `"BABBA"` needs 2 → drop `B` → `"ABBA"`, length 4 → answer **4**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | check every substring: `len − max count ≤ k` | O(n²) | O(m) |
| Window, recompute max | `max(count.values())` every step | O(26 · n) | O(m) |
| **Window + `maxf`** | keep the highest count seen, never decrease it | **O(n)** | O(m) |

## Q&A

**Why is "length − most frequent count" the number of replacements?**
The cheapest way to make the window all one letter is to keep the letter that's already there most often and replace every other character.

**Why don't we decrease `maxf` when `l` moves?**
`res` can only grow if a window is **longer** than any before, and a longer window only passes the check with a **bigger** `maxf` than before. `maxf` only grows from a real count of the character added on the right. So a stale (too big) `maxf` can keep an invalid window, but only at a length that was already reached, and it never inflates `res`.

In the example, at `r=6` the window `"ABBA"` has A=2, B=2, but `maxf` is still 3, so `4 − 3 = 1 ≤ k` passes. The window itself isn't valid, but length 4 was already a real answer earlier, so `res` stays correct.

**Could the `while` be an `if`?**
Yes. Because `maxf` never decreases, the window shrinks by at most one each step, so it only slides and never really shrinks. `while` is the general sliding-window shape and is just as fast here.

**Why a dict and not a set (like in problem 3)?**
Here duplicates are allowed in the window. You need **how many** of each letter, not just whether it's there.

## Conclusions

- "Longest window where at most k elements break the rule" → **sliding window**, valid while `length − maxf ≤ k`.
- Track counts in a map when the window may contain duplicates.
- The answer only grows when `maxf` grows, so `maxf` never has to decrease → O(n) instead of O(26 · n).
