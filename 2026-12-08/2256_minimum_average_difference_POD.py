class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_index, best_diff = 0, float("inf")
        for i, x in enumerate(nums):
            prefix += x
            left = prefix // (i + 1)
            right = (total - prefix) // (n - i - 1) if n - i - 1 > 0 else 0
            diff = abs(left - right)
            if diff < best_diff:
                best_diff = diff
                best_index = i
        return best_index
