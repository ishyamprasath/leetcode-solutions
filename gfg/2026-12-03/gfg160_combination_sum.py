# GFG 160: https://www.geeksforgeeks.org/problems/combination-sum-1587115620/1
class Solution:
    def targetSumComb(self, arr, target):
        arr = sorted(arr)
        res = []
        def go(i, rem, cur):
            if rem == 0:
                res.append(cur[:])
                return
            for j in range(i, len(arr)):
                if arr[j] > rem:
                    break
                cur.append(arr[j])
                go(j, rem - arr[j], cur)
                cur.pop()
        go(0, target, [])
        return res
