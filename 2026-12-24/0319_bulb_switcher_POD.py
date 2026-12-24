from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        # Only perfect squares have an unpaired divisor.
        return isqrt(n)
