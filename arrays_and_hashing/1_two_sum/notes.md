# 1. Two Sum

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`. Each input has exactly one solution, and you may not use the same element twice.

## Best approach - hash map, one pass (`best.py`)

Rewrite `a + b = target` as `b = target - a`. For each number, check whether its **complement** `target - num` has already been seen. A map from value to index answers that in O(1).

```python
num_map = {}                      # value -> index
for i, num in enumerate(nums):
    search = target - num
    if search in num_map:
        return [num_map[search], i]
    num_map[num] = i
```

- Time **O(n)**: one pass, and dict lookup/insert are O(1) on average
- Space **O(n)**: the map may hold every element

Example: `nums = [2,7,11,15]`, `target = 9`
- `i=0, num=2`: is 7 in `{}`? no → store `{2: 0}`
- `i=1, num=7`: is 2 in `{2: 0}`? yes → `[0, 1]`

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | check every pair `i < j` | O(n²) | O(1) |
| Sorting + two pointers | sort `(value, index)` pairs, move pointers inward | O(n log n) | O(n) |
| Hash map, two pass | store all values, then look up each complement | O(n) | O(n) |
| **Hash map, one pass** | look up the complement, *then* store | **O(n)** | O(n) |

## Q&A

**Why look up before inserting?**
This prevents using the same element twice. For `nums = [3, ...]`, `target = 6`, inserting first would find `3` (itself) and return `[0, 0]`. Looking up first means the map only holds *earlier* indices.

**What about duplicate values, like `[3, 3]`, `target = 6`?**
At `i=1`, the first `3` is already in the map → `[0, 1]`. The one-pass version handles this naturally.

**Why a dict and not a set?**
The answer needs **indices**, not values, so the map stores value → index.

**Why not sort + two pointers?**
Sorting costs O(n log n) and loses the original positions, so you'd have to carry indices along. Two pointers is the right tool when the input is **already sorted** (167. Two Sum II), where it needs only O(1) space.

## Conclusions

- "Find a pair with sum X" → **store what you've seen and look up the complement `target - num`**.
- Use a **dict when you need positions** and a set when you only need membership.
- Look up before inserting, so an element can't pair with itself.
