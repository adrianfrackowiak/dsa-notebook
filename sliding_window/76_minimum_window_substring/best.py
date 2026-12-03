class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_map = Counter(t)
        missing = len(t)
        l = 0
        best_l = 0
        best_len = len(s) + 1

        for r, c in enumerate(s):
            if t_map[c] > 0:
                missing -= 1
            t_map[c] -= 1

            while missing == 0:
                if r - l + 1 < best_len:
                    best_l, best_len = l, r - l + 1
                t_map[s[l]] += 1
                if t_map[s[l]] > 0:
                    missing += 1
                l += 1

        return '' if best_len == len(s) + 1 else s[best_l:best_l + best_len]
