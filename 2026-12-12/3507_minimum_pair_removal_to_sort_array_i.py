class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        nums = nums[:]
        ops = 0
        while any(nums[i] > nums[i + 1] for i in range(len(nums) - 1)):
            best = 0
            for i in range(1, len(nums) - 1):
                if nums[i] + nums[i + 1] < nums[best] + nums[best + 1]:
                    best = i
            nums[best:best + 2] = [nums[best] + nums[best + 1]]
            ops += 1
        return ops
