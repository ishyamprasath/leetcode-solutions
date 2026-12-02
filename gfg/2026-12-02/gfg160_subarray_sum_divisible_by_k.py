class Solution:
    def subCount(self, arr, k):
        c = {0: 1}; s = 0; res = 0
        for x in arr:
            s = (s + x) % k
            res += c.get(s, 0); c[s] = c.get(s, 0) + 1
        return res
