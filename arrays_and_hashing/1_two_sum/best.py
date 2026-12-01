class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_map = {}

        for i, num in enumerate(nums):
            search = target - num
            if search in num_map:
                return [num_map[search], i]

            num_map[num] = i

        return []
