# 121. Best Time to Buy and Sell Stock

You are given an array `prices` where `prices[i]` is the price of a stock on day `i`. Choose one day to buy and a **later** day to sell to maximize your profit. Return the maximum profit, or `0` if no profit is possible.

## Best approach - sliding window / two pointers (`best.py`)

`buy` is the day you bought, `sell` scans forward. If today's price is higher, compute the profit. If it's lower or equal, today is a better day to buy, so move `buy` here.

```python
buy = 0
sell = 1
max_p = 0

while sell < len(prices):
    if prices[sell] > prices[buy]:
        profit = prices[sell] - prices[buy]
        max_p = max(max_p, profit)
    else:
        buy = sell

    sell += 1

return max_p
```

- Time **O(n)**: `sell` moves forward by 1 each step
- Space **O(1)**: a few variables

Example: `prices = [7,1,5,3,6,4]`
- `buy=7`, sell at `1` → lower → `buy = 1`
- sell at `5` → profit 4
- sell at `3` → profit 2
- sell at `6` → profit **5**
- sell at `4` → profit 3 → answer **5**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | try every pair `buy < sell` | O(n²) | O(1) |
| **Two pointers** | move `buy` to any lower price, track the best profit | **O(n)** | **O(1)** |
| Min price so far | keep `min_price`, profit = `price - min_price` | O(n) | O(1) |

```python
# min-price variant: the same idea, written shorter
min_price = prices[0]
for price in prices:
    min_price = min(min_price, price)
    max_p = max(max_p, price - min_price)
```

## Q&A

**Why is it safe to move `buy` to a lower price?**
For any future sell day, buying at the lower price gives a bigger profit. The old buy day can never be the best choice again, so it can be dropped.

**What happens when a new minimum comes after the best trade, like `[2,4,1]`?**
`buy` moves to `1`, but `max_p` still remembers the profit of 2 from earlier. A later low only replaces the answer if a later high actually beats it.

**Why does the answer start at 0?**
If prices only fall, the best choice is to not trade at all, which is profit 0, never a negative value.

**Two pointers vs. min price: which is better?**
They're the same algorithm. The min-price version is shorter; the two-pointer version shows the **sliding window** pattern: the window `[buy, sell]` grows to the right and jumps its left edge when a better start appears.

## Conclusions

- "Best pair where the first comes before the second" → **one pass, remembering the best start so far**.
- Sliding window: move the right edge every step, and move the left edge only when it can't be part of a better answer.
- Keep the best answer in a separate variable so later moves don't lose it.
