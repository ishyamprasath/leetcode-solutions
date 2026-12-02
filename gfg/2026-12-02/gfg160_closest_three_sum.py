class Solution:
    def closest3Sum(self, arr, target):
        a = sorted(arr); n = len(a); best = None
        for i in range(n-2):
            l, r = i+1, n-1
            while l < r:
                s = a[i] + a[l] + a[r]
                if best is None or abs(s-target) < abs(best-target) or (abs(s-target) == abs(best-target) and s > best):
                    best = s
                if s == target: return s
                if s < target: l += 1
                else: r -= 1
        return best
