class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        collected = set()
        for ops, value in enumerate(reversed(nums), 1):
            if value <= k:
                collected.add(value)
            if len(collected) == k:
                return ops
        return len(nums)
