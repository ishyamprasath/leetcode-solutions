class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        lengths = [1] * len(nums)
        counts = [1] * len(nums)
        for i, value in enumerate(nums):
            for j in range(i):
                if nums[j] >= value:
                    continue
                candidate = lengths[j] + 1
                if candidate > lengths[i]:
                    lengths[i], counts[i] = candidate, counts[j]
                elif candidate == lengths[i]:
                    counts[i] += counts[j]
        best = max(lengths)
        return sum(count for length, count in zip(lengths, counts) if length == best)
