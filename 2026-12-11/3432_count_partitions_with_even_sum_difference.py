class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        # left - right = total - 2 * right, so the difference is even
        # exactly when the total sum is even; then every partition works.
        return len(nums) - 1 if sum(nums) % 2 == 0 else 0
