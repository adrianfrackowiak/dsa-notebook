# 11. Container With Most Water

You are given an integer array `height` of length `n`. There are `n` vertical lines; the `i`-th has height `height[i]`. Find two lines that, together with the x-axis, form a container that holds the most water, and return that maximum amount.

## Best approach - two pointers, move the shorter wall (`best.py`)

The area between walls `l` and `r` is `min(height[l], height[r]) * (r - l)`. Start with the widest container (both ends) and always move the **shorter** wall inward.

```python
l = 0
r = len(height) - 1
best = 0

while l < r:
    area = min(height[l], height[r]) * (r - l)
    if area > best:
        best = area

    if height[l] < height[r]:
        l += 1
    else:
        r -= 1

return best
```

- Time **O(n)**: one pointer moves each step, so at most n − 1 steps
- Space **O(1)**: two indices and `best`

Example: `height = [1,8,6,2,5,4,8,3,7]`
- `l=0 (1), r=8 (7)`: `1 · 8 = 8` → left is shorter → `l += 1`
- `l=1 (8), r=8 (7)`: `7 · 7 = 49` → right is shorter → `r -= 1`
- `l=1 (8), r=7 (3)`: `3 · 6 = 18` → `r -= 1`
- `l=1 (8), r=6 (8)`: `8 · 5 = 40` → equal → `r -= 1`
- … no later area beats it → **49**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | try every pair `i < j` | O(n²) | O(1) |
| **Two pointers** | start wide, move the shorter wall | **O(n)** | **O(1)** |

## Q&A

**Why is it safe to move the shorter wall?**
Say `height[l] < height[r]`. Any other container using wall `l` is **narrower** (`r` can only move closer) and still capped at height `height[l]`. So `l` can never beat the area just computed, and it can be discarded.

**Why not move the taller wall?**
Width shrinks, and the height is still capped by the same shorter wall, so the area can only get smaller or stay the same. Nothing can be gained.

**What if both walls have the same height?**
Moving either one is fine. With equal walls, any container between them is narrower and no taller than `height[l]`, so neither wall can do better with what's left.

**Why start from both ends?**
That's the widest possible container. From there, each step gives up width and only continues if a taller wall could make up for it.

## Conclusions

- "Best pair in an array where width = distance" → **two pointers from both ends**.
- Each step, discard the side that **can't possibly improve** the answer: that's what makes the greedy move correct.
- Two pointers turns an O(n²) all-pairs search into O(n).
