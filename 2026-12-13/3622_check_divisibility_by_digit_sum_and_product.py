class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digits = [int(d) for d in str(n)]
        product = 1
        for d in digits:
            product *= d
        return n % (sum(digits) + product) == 0
