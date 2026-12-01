class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        nums = sorted(nums)
        i, j = 0, len(nums) - 1
        sums = set()
        while i < j:
            sums.add(nums[i] + nums[j])
            i += 1
            j -= 1
        return len(sums)
