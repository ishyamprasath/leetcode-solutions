class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        # sumOdd = n^2, sumEven = n(n+1); gcd = n * gcd(n, n+1) = n
        return n
