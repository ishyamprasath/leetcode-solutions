class Solution:
    def countAtMostK(self, arr, k):
        c = {}; l = 0; res = 0
        for r, x in enumerate(arr):
            c[x] = c.get(x, 0) + 1
            while len(c) > k:
                c[arr[l]] -= 1
                if c[arr[l]] == 0: del c[arr[l]]
                l += 1
            res += r - l + 1
        return res
