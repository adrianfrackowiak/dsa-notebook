# 271. Encode and Decode Strings

Design an algorithm to encode a list of strings into a single string, and decode it back into the original list. The strings may contain **any characters**.

## Best approach - length prefix + delimiter (`best.py`)

Write each string as `<length>#<string>`. When decoding, read digits up to the `#`, then take exactly `length` characters. The contents are never searched, so they can contain anything, including `#` and digits.

```python
def encode(self, strs):
    return "".join(f"{len(s)}#{s}" for s in strs)

def decode(self, s):
    result, i = [], 0
    while i < len(s):
        j = s.index("#", i)                          # end of the length field
        length = int(s[i:j])
        result.append(s[j + 1 : j + 1 + length])
        i = j + 1 + length                           # jump to the next length field
    return result
```

- Time **O(m)**: m = total number of characters; each one is read once
- Space **O(m)**: the encoded string / the output list (O(1) extra apart from that)

Example: `["neet", "code"]` → `"4#neet4#code"`
- `i=0`: `#` at 1, length 4 → `"neet"`, jump to `i=6`
- `i=6`: `#` at 7, length 4 → `"code"`, jump to `i=12` → done

Tricky input: `["3#x", ""]` → `"3#3#x0#"` decodes correctly, because after reading `3` the decoder takes `"3#x"` blindly.

## Comparison

| Approach | Idea | Works for any characters? | Time |
|---|---|---|---|
| Join with a delimiter, e.g. `",".join(strs)` | split on the delimiter | no: breaks when a string contains `,` | O(m) |
| Escaping | escape the delimiter inside strings | yes, but fiddly | O(m) |
| Lengths header | `"4,4,#neetcode"`: all lengths first, then the data | yes | O(m) |
| **Length prefix** | `"4#neet4#code"` | **yes** | **O(m)** |

## Q&A

**Why isn't a delimiter alone enough?**
Any delimiter you choose can appear inside a string. `["a,b"]` and `["a", "b"]` would both encode to `"a,b"`, so decoding is ambiguous.

**So why is the `#` safe here?**
The decoder only looks for `#` at the start of a block, where the next `#` is always the one right after the digits. After that it **jumps over** `length` characters without looking at them, so a `#` inside a string is never read as a delimiter.

**Why is `#` needed at all, couldn't you just write the length?**
Lengths can have several digits. In `"12abc..."` you can't tell whether the length is 1 or 12. The `#` marks where the number ends. (An alternative is a fixed-width length, e.g. always 4 digits.)

**What about an empty list vs. a list with one empty string?**
`[]` → `""` and `[""]` → `"0#"`. They are different, so both decode correctly.

## Conclusions

- To serialize arbitrary data → **prefix each item with its length**, then read by count instead of searching for a separator.
- A plain delimiter only works if it can never appear in the data.
- The same idea is used in real protocols, e.g. HTTP `Content-Length` and length-prefixed binary formats.
