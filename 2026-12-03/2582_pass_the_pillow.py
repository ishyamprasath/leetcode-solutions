class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        cycle = 2 * (n - 1)
        time %= cycle
        if time < n:
            return time + 1
        return 2 * n - 1 - time
