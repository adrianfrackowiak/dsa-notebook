class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        hash_set = set(nums)
        res = 0

        for num in hash_set:
            if num - 1 not in hash_set:
                length = 1
                while num + length in hash_set:
                    length += 1
                res = max(res, length)

        return res
