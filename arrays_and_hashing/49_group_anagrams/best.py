from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        words_map = defaultdict(list)
        for word in strs:
            counts = 26 * [0]
            for c in word:
                counts[ord(c) - ord('a')] += 1
            words_map[tuple(counts)].append(word)

        return list(words_map.values())
