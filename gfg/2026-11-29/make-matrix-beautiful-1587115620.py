class Solution:
    def balanceSums(self, mat):
        n = len(mat)
        row_sums = [sum(row) for row in mat]
        col_sums = [sum(mat[i][j] for i in range(n)) for j in range(n)]
        target = max(max(row_sums), max(col_sums))
        return target * n - sum(row_sums)
