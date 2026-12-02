class Solution:
    def hasTripletSum(self, arr, target):
        a = sorted(arr); n = len(a)
        for i in range(n-2):
            l, r = i+1, n-1
            while l < r:
                s = a[i] + a[l] + a[r]
                if s == target: return True
                if s < target: l += 1
                else: r -= 1
        return False
