class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        left = 0
        for i, value in enumerate(nums):
            if 2 * left + value == total:
                return i
            left += value
        return -1
