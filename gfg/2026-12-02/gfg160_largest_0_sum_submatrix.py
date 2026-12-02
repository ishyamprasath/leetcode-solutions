class Solution:
    def zeroSumSubmat(self, mat):
        n = len(mat); m = len(mat[0]); best = 0
        for top in range(n):
            col = [0]*m
            for bot in range(top, n):
                row = mat[bot]
                for c in range(m): col[c] += row[c]
                seen = {0: -1}; s = 0; h = bot - top + 1
                for c in range(m):
                    s += col[c]
                    if s in seen: best = max(best, h*(c - seen[s]))
                    else: seen[s] = c
        return best
