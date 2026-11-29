class Solution:
    def rotateMatrix(self, mat):
        n = len(mat)
        for i in range(n // 2):
            top, bottom = mat[i], mat[n - 1 - i]
            for j in range(n):
                top[j], bottom[n - 1 - j] = bottom[n - 1 - j], top[j]
        if n % 2 == 1:
            mat[n // 2].reverse()
        return mat
