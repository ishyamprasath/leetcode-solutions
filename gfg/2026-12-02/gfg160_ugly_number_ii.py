class Solution:
    def uglyNumber(self, n):
        ugly = [1] * n
        i2 = i3 = i5 = 0
        for k in range(1, n):
            a, b, c = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
            v = min(a, b, c)
            ugly[k] = v
            if v == a:
                i2 += 1
            if v == b:
                i3 += 1
            if v == c:
                i5 += 1
        return ugly[n - 1]
