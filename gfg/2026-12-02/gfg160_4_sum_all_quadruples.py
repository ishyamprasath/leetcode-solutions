class Solution:
    def fourSum(self, arr, target):
        a = sorted(arr); n = len(a); res = set()
        for i in range(n-3):
            for j in range(i+1, n-2):
                l, r = j+1, n-1
                while l < r:
                    t = a[i] + a[j] + a[l] + a[r]
                    if t == target:
                        res.add((a[i], a[j], a[l], a[r])); l += 1; r -= 1
                    elif t < target: l += 1
                    else: r -= 1
        return [list(q) for q in sorted(res)]
