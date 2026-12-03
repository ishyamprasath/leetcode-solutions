# GFG 160: https://www.geeksforgeeks.org/problems/the-celebrity-problem/1
class Solution:
    def celebrity(self, mat):
        n = len(mat)
        c = 0
        for i in range(1, n):
            if mat[c][i]:
                c = i
        for i in range(n):
            if i != c and (mat[c][i] or not mat[i][c]):
                return -1
        return c
