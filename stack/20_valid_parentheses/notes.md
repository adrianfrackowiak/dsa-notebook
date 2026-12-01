# 20. Valid Parentheses

Given a string `s` containing just the characters `(`, `)`, `{`, `}`, `[` and `]`, determine if the input string is valid: every open bracket is closed by the same type of bracket, in the correct order.

## Best approach - stack (`best.py`)

The most recently opened bracket must be closed first, which is **last in, first out**, i.e. a stack.

1. Push every opening bracket.
2. For a closing bracket, the top of the stack must be its matching opener. If so, pop it; otherwise the string is invalid.
3. At the end the stack must be empty (nothing left unclosed).

```python
stack = []
close_to_open = {']': '[', '}': '{', ')': '('}

if len(s) % 2 == 1:
    return False

for p in s:
    if p in close_to_open:
        if stack and stack[-1] == close_to_open[p]:
            stack.pop()
        else:
            return False
    else:
        stack.append(p)

return not stack
```

- Time **O(n)**: one pass; push, pop and dict lookup are O(1)
- Space **O(n)**: e.g. `"(((("` puts everything on the stack

Example: `s = "{[]}"`
- `{` → push → `['{']`
- `[` → push → `['{', '[']`
- `]` → top is `[` ✓ → pop → `['{']`
- `}` → top is `{` ✓ → pop → `[]` → empty → **True**

## Comparison

| Approach | Idea | Time | Space |
|---|---|---|---|
| Brute force | repeatedly remove `"()"`, `"[]"`, `"{}"` until nothing changes | O(n²) | O(n) |
| **Stack** | push openers, match closers against the top | **O(n)** | O(n) |

## Q&A

**Why map closing → opening and not the other way round?**
When you meet a closer, you need to know which opener must be on top. `close_to_open[p]` answers that directly, and `p in close_to_open` also tells you whether `p` is a closer at all.

**Why check `stack` before `stack[-1]`?**
For input like `"]"` the stack is empty, and `stack[-1]` would raise `IndexError`. An empty stack on a closer means invalid.

**Why `return not stack` instead of `True`?**
For `"(("` no closer ever fails, but two openers are left unclosed. Only an empty stack means everything matched.

**What does `len(s) % 2 == 1` give?**
A valid string always has an even length (brackets come in pairs), so an odd length can be rejected immediately. It's an extra early exit; it doesn't change the complexity.

**Why does `"([)]"` fail?**
At `)` the top of the stack is `[`, not `(`. The counts are balanced, but the **order** is wrong, which is why counting alone isn't enough and you need a stack.

## Conclusions

- "Nested / matching pairs, most recent first" → **stack**.
- Use a map from closer to opener to match pairs in O(1).
- Check for an empty stack both when popping and at the end.
