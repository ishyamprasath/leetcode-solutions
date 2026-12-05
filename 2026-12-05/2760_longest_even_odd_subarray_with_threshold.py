class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        best = 0
        length = 0
        for i, x in enumerate(nums):
            if x > threshold:
                length = 0
            elif length > 0 and x % 2 != nums[i - 1] % 2:
                length += 1
            elif x % 2 == 0:
                length = 1
            else:
                length = 0
            best = max(best, length)
        return best
