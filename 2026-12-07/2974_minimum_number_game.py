class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        nums = sorted(nums)
        result = []
        for i in range(0, len(nums), 2):
            result.extend([nums[i + 1], nums[i]])
        return result
