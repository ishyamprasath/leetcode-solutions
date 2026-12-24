class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        ending_here = total = 0
        for index in range(2, len(nums)):
            if nums[index] - nums[index - 1] == nums[index - 1] - nums[index - 2]:
                ending_here += 1
                total += ending_here
            else:
                ending_here = 0
        return total
