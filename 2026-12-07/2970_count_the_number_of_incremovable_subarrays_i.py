class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(n):
            for j in range(i, n):
                rest = nums[:i] + nums[j + 1:]
                if all(rest[t] < rest[t + 1] for t in range(len(rest) - 1)):
                    count += 1
        return count
