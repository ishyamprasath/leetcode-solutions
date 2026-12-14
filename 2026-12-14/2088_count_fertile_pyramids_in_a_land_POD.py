class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g):
            # f[j] = height of the largest pyramid with apex at (i, j), built from the bottom up.
            m, n = len(g), len(g[0])
            total = 0
            below = g[m - 1][:]
            for i in range(m - 2, -1, -1):
                cur = [0] * n
                row = g[i]
                for j in range(n):
                    if row[j]:
                        if 0 < j < n - 1:
                            cur[j] = min(below[j - 1], below[j], below[j + 1]) + 1
                        else:
                            cur[j] = 1
                        total += cur[j] - 1
                below = cur
            return total

        return count(grid) + count(grid[::-1])
