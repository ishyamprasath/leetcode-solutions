


class Solution:
    def distinctIntegers(self, n: int) -> int:
        # every x from 2..n eventually appears (x-1 divides... n % (n-1) == 1)
        return 1 if n == 1 else n - 1
