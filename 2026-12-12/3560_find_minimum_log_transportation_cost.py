class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        longest = max(n, m)
        if longest <= k:
            return 0
        return (longest - k) * k
