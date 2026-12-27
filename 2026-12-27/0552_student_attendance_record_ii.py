class Solution:
    def checkRecord(self, n: int) -> int:
        mod = 10**9 + 7
        no_absence = [1, 0, 0]
        one_absence = [0, 0, 0]
        for _ in range(n):
            no_absence, one_absence = (
                [sum(no_absence) % mod, no_absence[0], no_absence[1]],
                [(sum(one_absence) + sum(no_absence)) % mod, one_absence[0], one_absence[1]],
            )
        return (sum(no_absence) + sum(one_absence)) % mod
