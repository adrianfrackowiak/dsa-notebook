# 238. Product of Array Except Self

Given an integer array `nums`, return an array `answer` where `answer[i]` is the product of all elements of `nums` except `nums[i]`. It must run in O(n) time **without using division**.

## Best approach - prefix & postfix in the output array (`best.py`)

Product except self = (product of everything **left** of `i`) × (product of everything **right** of `i`).

1. Left to right: write the running **prefix** product into `res[i]` *before* multiplying in `nums[i]`, so it excludes `nums[i]`.
2. Right to left: multiply `res[i]` by the running **postfix** product, again *before* including `nums[i]`.

```python
res = [1] * len(nums)

prefix = 1
for i in range(len(nums)):
    res[i] = prefix
    prefix *= nums[i]

postfix = 1
for i in range(len(nums) - 1, -1, -1):
    res[i] *= postfix
    postfix *= nums[i]
```

- Time **O(n)**: two passes
- Space **O(1) extra**: only `prefix` and `postfix`; the output array doesn't count

Example: `nums = [1,2,3,4]`
- after pass 1 (left products): `res = [1, 1, 2, 6]`
- right products: `[24, 12, 4, 1]`
- after pass 2: `res = [1·24, 1·12, 2·4, 6·1] = [24, 12, 8, 6]`

## Comparison

| Approach | Idea | Time | Extra space |
|---|---|---|---|
| Brute force | for each `i`, multiply all `j != i` | O(n²) | O(1) |
| Division | total product // `nums[i]`, with special handling for zeros | O(n) | O(1) |
| Prefix & suffix arrays | `pref[i] * suff[i]` from two separate arrays | O(n) | O(n) |
| **Prefix & postfix in `res`** | left products in `res`, then multiply by a running right product | **O(n)** | **O(1)** |

## Q&A

**Why not just divide the total product by `nums[i]`?**
The problem forbids division. Zeros also break it: you'd divide by 0, so you would have to count zeros separately (two or more zeros → everything is 0; exactly one zero → only that position is nonzero).

**Why assign `res[i] = prefix` *before* `prefix *= nums[i]`?**
`res[i]` must exclude `nums[i]`. Updating the prefix afterwards means `res[i]` holds the product of `nums[0..i-1]` only. Doing it the other way round is the classic off-by-one bug.

**How does it get from O(n) to O(1) extra space?**
The output array stores the prefix products, so no separate `pref` array is needed. The suffix side never needs to be stored either, because the backward pass uses it immediately through one running variable.

**Why does the output array not count as extra space?**
It is required to return the answer anyway. The problem says the output array doesn't count toward space complexity.

## Conclusions

- "Combine everything except position i" → **prefix × suffix**.
- Replace repeated work with **precomputed running products**, just like prefix sums.
- Reuse the output array for one side and a single running variable for the other to get **O(1) extra space**.
