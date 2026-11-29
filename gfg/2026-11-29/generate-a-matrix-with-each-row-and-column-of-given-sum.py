class Solution:
    def generateMatrix(self, rowSum, colSum):
        rows, cols = list(rowSum), list(colSum)
        mat = [[0] * len(cols) for _ in range(len(rows))]
        i = j = 0
        while i < len(rows) and j < len(cols):
            v = min(rows[i], cols[j])
            mat[i][j] = v
            rows[i] -= v
            cols[j] -= v
            if rows[i] == 0:
                i += 1
            else:
                j += 1
        return mat
