# GFG 160: https://www.geeksforgeeks.org/problems/subsets-1613027340/1
class Solution:
    def subsets(self, arr):
        res = []
        n = len(arr)
        for mask in range(1 << n):
            res.append([arr[i] for i in range(n) if mask >> i & 1])
        return res
