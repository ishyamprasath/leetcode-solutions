class Solution:
    def minOperations(self, nums: List[int]) -> int:
        # One operation on the whole array makes every element equal.
        return 0 if len(set(nums)) == 1 else 1
