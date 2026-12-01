# 217. Contains Duplicate

Given an integer array `nums`, return `true` if any value appears at least twice in the array, and return `false` if every element is distinct.

## Best approach - hash set, early exit (`best.py`)

Walk the array and remember every number seen so far in a set. If the current number is already in the set, return `True` right away.

- Time **O(n)**: one pass, and set lookup/insert are O(1) on average
- Space **O(n)**: the set may hold every element

```python
# one-liner variant
return len(set(nums)) < len(nums)
```

## Q&A

**Why a set rather than a list for `hashset`?**
`x in list` is O(n), which makes the whole algorithm O(n²). `x in set` is O(1) on average because sets are hash tables.

**Hash set vs. the one-liner: which is better?**
Both are O(n). The loop can stop at the first duplicate. The one-liner always builds the full set, but it is shorter and often fast in practice because `set()` runs in C.

**When would sorting be the better choice?**
When extra memory is tight. You trade time (O(n log n)) for O(1) extra space with an in-place sort.

## Conclusions

- "Have I seen this before?" → **hash set**. This is the core pattern of the arrays & hashing section.
- It's a classic time/space trade-off: hashing gives O(n) time with O(n) space, and sorting gives O(n log n) time with O(1) space.
