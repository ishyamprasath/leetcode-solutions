class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        ordered = sorted(nums)
        median = ordered[len(ordered) // 2]
        return sum(abs(value - median) for value in ordered)
