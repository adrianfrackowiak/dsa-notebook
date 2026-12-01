# 347. Top K Frequent Elements

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. You may return the answer in any order.

## First approach - `Counter.most_common` (`counter.py`)

```python
return [num for num, _ in Counter(nums).most_common(k)]
```

Count occurrences, then pick the `k` largest counts. Under the hood, `most_common(k)` uses `heapq.nlargest`, so it keeps a heap of size `k`.

- Time **O(n log k)**: counting is O(n), and each of up to n distinct values is pushed through a heap of size k
- Space **O(n)**: the counter

## Best approach - bucket sort by frequency (`best.py`)

1. Count occurrences in a dict.
2. Make `freq` with `n + 1` buckets: `freq[c]` = the numbers that appear exactly `c` times.
3. Walk the buckets from the highest index down and collect numbers until you have `k`.

```python
freq = [[] for _ in range(len(nums) + 1)]
for num, c in counts.items():
    freq[c].append(num)

for i in range(len(freq) - 1, 0, -1):
    for num in freq[i]:
        res.append(num)
        if len(res) == k:
            return res
```

- Time **O(n)**
- Space **O(n)**: the counter plus n + 1 buckets

Example: `nums = [1,1,1,2,2,3]`, `k = 2`
- `counts = {1: 3, 2: 2, 3: 1}`
- `freq = [[], [3], [2], [1], [], [], []]` (index = frequency)
- Read from the end: 6, 5 and 4 are empty, then 3 gives `1` and 2 gives `2` → `[1, 2]`

## Comparison

| | `most_common` (heap) | Bucket sort |
|---|---|---|
| Time | O(n log k) | **O(n)** |
| Space | O(n) | O(n) |
| Code | one line | ~10 lines |
| Uses comparisons? | yes (heap) | no, the array index is the order |

## Why is bucket sort faster?

Any sort that **compares** elements costs at least O(n log n), or O(n log k) with a heap of size k. Bucket sort skips comparisons: it uses the count itself as an **array index**, so placing a number is O(1), and reading the array backwards already gives descending order.

This only works because the key has a **small, known range**. A number can appear at most `n` times, so frequencies fit in `1..n`, which means n + 1 buckets cover every case. Order inside a bucket doesn't matter, so buckets never need sorting. (Strictly speaking, this is closer to counting sort.)

## Q&A

**The bucket loop is a loop inside a loop. Why isn't it O(n²)?**
Count the total work, not the nesting. The outer loop visits n + 1 buckets. The inner loop only visits what is *in* each bucket, and every number sits in exactly one bucket, so all inner iterations together are at most n. That's O(n) + O(n) = O(n).

**Why `n + 1` buckets and not `n`?**
The index is the frequency, which ranges from 1 to n. Index 0 is unused (no number appears 0 times).

**Which one should I use in an interview?**
Mention `Counter.most_common` / the heap first as the quick, readable solution, then give bucket sort when asked for better than O(n log n). The follow-up on LeetCode asks for exactly that.

## Conclusions

- "Top k by frequency" → **count with a hash map, then pick the top k**.
- If the key you sort by is bounded (here 1..n), replace sorting with **array indexing** and go from O(n log n) to O(n).
- A nested loop is not automatically O(n²). Sum the work the inner loop does across all outer iterations.
