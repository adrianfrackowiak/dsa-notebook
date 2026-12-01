# 128. Longest Consecutive Sequence

Given an unsorted array of integers `nums`, return the length of the longest consecutive elements sequence. The algorithm must run in O(n) time.

## Best approach - hash set, count only from sequence starts (`best.py`)

1. Put every number into a set for O(1) lookups.
2. A number is the **start** of a sequence if `num - 1` is not in the set.
3. Only from a start, count upward while `num + length` is in the set, and keep the max.

```python
hash_set = set(nums)
res = 0
for num in hash_set:
    if num - 1 not in hash_set:          # start of a sequence
        length = 1
        while num + length in hash_set:
            length += 1
        res = max(res, length)
```

- Time **O(n)**: building the set + each number is visited by `while` at most once
- Space **O(n)**: the set

Example: `nums = [100,4,200,1,3,2]`
- starts: `100` (no 99), `200` (no 199), `1` (no 0); `2`, `3`, `4` are skipped
- `1 → 2 → 3 → 4` gives 4; `100` and `200` give 1 → answer **4**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | from *every* number, count upward in a set | O(n²) | O(n) |
| Sorting | sort, then scan neighbours, skip duplicates, reset on gaps | O(n log n) | O(1)–O(n) |
| **Hash set** | count only from numbers with no `num - 1` | **O(n)** | O(n) |
| Hash map | store sequence length at both ends, merge neighbours in O(1) | O(n) | O(n) |

## Q&A

**There's a `while` inside a `for`. Why isn't it O(n²)?**
The `while` only runs from a sequence **start**, and each number belongs to exactly one sequence. So all `while` iterations together touch every number at most once: O(n) + O(n) = O(n).

**Why loop over the set and not over `nums`?**
Duplicates. With `nums = [1, 1, 1, ..., 2, 3, ..., n]`, every copy of `1` is a start and re-walks the whole sequence, which is O(n²). The set holds each start once.

**Why keep `res = max(res, length)` instead of `res = length`?**
`res = length` returns the length of the *last* sequence found, not the longest. `[1, 2, 3, 10]` returns 1 instead of 3. The examples from the problem pass by luck, because there the longest sequence happens to come last.

**Why not just sort?**
Sorting is simple and correct, but O(n log n) breaks the O(n) requirement.

**What about empty input?**
The loop never runs, so `res` stays 0, which is the correct answer.

## Conclusions

- "Consecutive values in an unsorted array, in O(n)" → **hash set + start only where `num - 1` is missing**.
- Skipping work that another iteration will do anyway is what turns O(n²) into O(n).
- A nested loop is not automatically O(n²). Count the total work, as in 347.
- Track the best answer with `max` instead of overwriting it.
