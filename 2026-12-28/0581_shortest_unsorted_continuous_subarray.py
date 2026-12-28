class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        highest = float('-inf')
        lowest = float('inf')
        left, right = 0, -1
        for i, value in enumerate(nums):
            highest = max(highest, value)
            if value < highest:
                right = i
            j = len(nums) - 1 - i
            lowest = min(lowest, nums[j])
            if nums[j] > lowest:
                left = j
        return right - left + 1
