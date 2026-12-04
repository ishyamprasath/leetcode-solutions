class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        suffix = [0] * (n + 1)
        seen = set()
        for i in range(n - 1, -1, -1):
            seen.add(nums[i])
            suffix[i] = len(seen)
        result = []
        seen = set()
        for i in range(n):
            seen.add(nums[i])
            result.append(len(seen) - suffix[i + 1])
        return result
