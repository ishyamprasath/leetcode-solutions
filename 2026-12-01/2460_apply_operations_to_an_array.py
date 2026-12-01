class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        nums = nums[:]
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        non_zero = [x for x in nums if x != 0]
        return non_zero + [0] * (len(nums) - len(non_zero))
