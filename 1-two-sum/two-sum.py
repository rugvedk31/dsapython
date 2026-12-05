class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for index, number in enumerate(nums):
            needed_number = target - number
            if needed_number in seen:
                return [seen[needed_number], index]
            seen[number] = index
        return[]