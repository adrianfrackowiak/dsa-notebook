# 15. 3Sum

Given an integer array `nums`, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i`, `j` and `k` are distinct and `nums[i] + nums[j] + nums[k] == 0`. The solution set must not contain duplicate triplets.

## Best approach - sort + two pointers (`best.py`)

Fix the first number `n`, then the problem becomes **Two Sum II** on the sorted rest: find `nums[l] + nums[r] == -n` with two pointers.

1. Sort `nums`.
2. For each `n` (index `i`): stop if `n > 0`; skip it if it equals the previous number.
3. Two pointers `l = i + 1`, `r = end`: sum too big → `r -= 1`, too small → `l += 1`, zero → save the triplet and move on, skipping duplicate `l` values.

```python
res = []
nums.sort()

for i, n in enumerate(nums):
    if n > 0:
        break

    if i > 0 and n == nums[i - 1]:
        continue

    l = i + 1
    r = len(nums) - 1

    while l < r:
        s = n + nums[r] + nums[l]

        if s > 0:
            r -= 1
        elif s < 0:
            l += 1
        else:
            res.append([n, nums[l], nums[r]])
            r -= 1
            l += 1
            while l < r and nums[l] == nums[l - 1]:
                l += 1

return res
```

- Time **O(n²)**: sort O(n log n), then an O(n) two-pointer pass for each `i`
- Space **O(1) extra**: not counting the output and the sort (Python's sort may use up to O(n))

Example: `nums = [-1,0,1,2,-1,-4]` → sorted `[-4,-1,-1,0,1,2]`
- `n=-4`: no pair sums to 4
- `n=-1` (i=1): finds `[-1,-1,2]` and `[-1,0,1]`
- `n=-1` (i=2): same as previous → skip
- `n=0`: no pair sums to 0 in `[1,2]`
- `n=1`: `> 0` → stop → `[[-1,-1,2], [-1,0,1]]`

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | every triplet `i < j < k`, dedupe with a set of sorted tuples | O(n³) | O(m) |
| Hash map | fix two numbers, look up the third in a map | O(n²) | O(n) |
| **Sort + two pointers** | fix one number, Two Sum II on the rest | **O(n²)** | **O(1)** |

## Q&A

**Why sort first?**
Sorting enables two pointers (move left for a bigger sum, right for a smaller one) and puts duplicates next to each other, so they're easy to skip.

**Why `if n > 0: break`?**
The array is sorted, so `nums[l]` and `nums[r]` are ≥ `n`. If the smallest number of the triplet is positive, the sum can never be 0.

**Why compare with `nums[i - 1]` and not `nums[i + 1]`?**
Comparing with the previous number still lets the *first* copy run, so `[-1, -1, 2]` (which uses two `-1`s) is found. Skipping when `n == nums[i + 1]` would skip the first copy, and that triplet would be lost.

**Why only skip duplicates of `l` after a match, not `r`?**
With `n` and `nums[l]` fixed, the third number is determined (`-n - nums[l]`). Once `l` moves to a new value, any old duplicate `r` value can't produce a triplet anymore, so the loop handles it naturally.

**Why is O(n²) the best possible?**
The output itself can contain on the order of n² triplets, so no algorithm can be faster in the worst case.

## Conclusions

- "k-Sum" → **sort, fix k − 2 numbers, then two pointers** for the last pair: 3Sum = loop + Two Sum II.
- Sorting puts duplicates next to each other: skip them by comparing with the **previous** element.
- In a sorted array, use the values to stop early (`n > 0` → break).
