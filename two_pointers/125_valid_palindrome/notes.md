# 125. Valid Palindrome

A phrase is a palindrome if, after converting all uppercase letters to lowercase and removing all non-alphanumeric characters, it reads the same forward and backward. Given a string `s`, return `true` if it is a palindrome, or `false` otherwise.

## Best approach - two pointers, in place (`best.py`)

Start one pointer at each end and move them toward the middle. Skip anything that isn't a letter or digit, and compare the rest case-insensitively.

```python
l = 0
r = len(s) - 1

while l < r:
    if not s[l].isalnum():
        l += 1
        continue

    if not s[r].isalnum():
        r -= 1
        continue

    if s[l].lower() != s[r].lower():
        return False

    l += 1
    r -= 1

return True
```

- Time **O(n)**: `l` only moves right and `r` only moves left, so each character is visited at most once
- Space **O(1)**: just two indices, no new string

Example: `s = "A man, a plan..."` (start)
- `l` at `A`, `r` at the last `a` → `a == a` ✓ → move both
- `l` hits `" "` → not alnum → skip
- … continue until `l >= r` → **True**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Clean + reverse | `t = "".join(c.lower() for c in s if c.isalnum())`, then `t == t[::-1]` | O(n) | O(n) |
| **Two pointers** | compare from both ends, skip non-alnum on the fly | **O(n)** | **O(1)** |

## Q&A

**Why is two pointers better if both are O(n)?**
Clean + reverse builds two new strings (the cleaned one and its reverse), so it needs O(n) extra memory. Two pointers works directly on `s` with O(1) extra memory, and it can stop at the first mismatch.

**Why `continue` after skipping a character?**
After moving `l` (or `r`), the loop must re-check `l < r` and re-check the new character, which might also be non-alphanumeric. `continue` restarts the loop to do exactly that.

**Why `l < r` and not `l <= r`?**
When `l == r` both point to the same middle character, which always matches itself. There's nothing left to compare.

**Why compare with `.lower()`?**
The problem ignores case: `"Aa"` is a palindrome. Note that `"0P"` is **not**: `0` and `p` differ even after lowering, so digits must be kept, not skipped.

**What if `isalnum()` isn't allowed (e.g. in an interview)?**
Write your own check with character codes:
`ord('a') <= ord(c) <= ord('z') or ord('A') <= ord(c) <= ord('Z') or ord('0') <= ord(c) <= ord('9')`.
(Python's `isalnum()` also accepts Unicode letters like `é`, but LeetCode inputs are ASCII.)

## Conclusions

- "Compare a sequence with itself from both ends" → **two pointers moving inward**.
- Skipping/filtering on the fly avoids building a new string, so the space drops from O(n) to O(1).
- Inside the loop, re-check the boundary (`l < r`) every time a pointer moves.
