class Solution:
    def minRemovals(self, arr, k):
        n = len(arr); t = sum(arr) - k
        if t < 0: return -1
        if t == 0: return n
        best = -1; l = 0; s = 0
        for r in range(n):
            s += arr[r]
            while s > t:
                s -= arr[l]; l += 1
            if s == t: best = max(best, r-l+1)
        return -1 if best < 0 else n - best
