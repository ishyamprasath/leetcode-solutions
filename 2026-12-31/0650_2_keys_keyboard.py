class Solution:
    def minSteps(self, n: int) -> int:
        steps = 0
        factor = 2
        while factor * factor <= n:
            while n % factor == 0:
                steps += factor
                n //= factor
            factor += 1
        return steps + (n if n > 1 else 0)
