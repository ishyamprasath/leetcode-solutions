from collections import Counter


class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        freq = Counter(nums)
        return sum(x * c for x, c in freq.items() if c % k == 0)
