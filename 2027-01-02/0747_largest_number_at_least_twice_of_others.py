class Solution:
    def dominantIndex(self, nums):
        index = nums.index(max(nums))
        return index if all(i == index or nums[index] >= 2 * value
                            for i, value in enumerate(nums)) else -1
