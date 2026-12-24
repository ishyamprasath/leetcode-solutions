class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low, high = max(nums), sum(nums)
        while low < high:
            limit = (low + high) // 2
            groups = 1
            total = 0
            for value in nums:
                if total + value > limit:
                    groups += 1
                    total = 0
                total += value
            if groups <= k:
                high = limit
            else:
                low = limit + 1
        return low
