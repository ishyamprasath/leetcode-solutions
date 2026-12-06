class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)
        best = float("inf")
        for j in range(1, n - 1):
            left = min(nums[:j])
            right = min(nums[j + 1:])
            if left < nums[j] and right < nums[j]:
                best = min(best, left + nums[j] + right)
        return -1 if best == float("inf") else best
