class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        best = nums.copy()
        for left in range(len(nums) - 2, -1, -1):
            for right in range(left + 1, len(nums)):
                best[right] = max(nums[left] - best[right], nums[right] - best[right - 1])
        return best[-1] >= 0
