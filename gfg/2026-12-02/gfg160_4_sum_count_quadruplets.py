class Solution:
    def countSum(self, arr, target):
        n = len(arr); d = {}; res = 0
        for j in range(n):
            for l in range(j+1, n):
                res += d.get(target - arr[j] - arr[l], 0)
            for i in range(j):
                s = arr[i] + arr[j]; d[s] = d.get(s, 0) + 1
        return res
