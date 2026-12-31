from functools import cache

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        target, remainder = divmod(sum(nums), k)
        if remainder or max(nums) > target:
            return False
        nums.sort()
        full = (1 << len(nums)) - 1

        @cache
        def solve(mask, current):
            if mask == full:
                return True
            previous = None
            for i, value in enumerate(nums):
                if current + value > target:
                    break
                bit = 1 << i
                if mask & bit or value == previous:
                    continue
                if solve(mask | bit, (current + value) % target):
                    return True
                previous = value
            return False

        return solve(0, 0)
