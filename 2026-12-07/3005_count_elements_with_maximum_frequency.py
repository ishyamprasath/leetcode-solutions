class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        freq = Counter(nums)
        top = max(freq.values())
        return sum(c for c in freq.values() if c == top)
