class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        best = [[0] * (n + 1) for _ in range(m + 1)]
        for word in strs:
            zeros = word.count('0')
            ones = len(word) - zeros
            for z in range(m, zeros - 1, -1):
                for o in range(n, ones - 1, -1):
                    best[z][o] = max(best[z][o], 1 + best[z - zeros][o - ones])
        return best[m][n]
