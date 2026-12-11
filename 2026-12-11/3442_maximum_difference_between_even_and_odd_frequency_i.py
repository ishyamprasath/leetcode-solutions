class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s).values()
        max_odd = max(f for f in freq if f % 2 == 1)
        min_even = min(f for f in freq if f % 2 == 0)
        return max_odd - min_even
