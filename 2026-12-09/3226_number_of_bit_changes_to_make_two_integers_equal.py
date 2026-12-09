class Solution:
    def minChanges(self, n: int, k: int) -> int:
        # We can only turn 1s of n into 0s, so k must be a subset of n.
        if n & k != k:
            return -1
        return bin(n ^ k).count("1")
