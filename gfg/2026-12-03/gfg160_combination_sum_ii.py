# GFG 160: https://www.geeksforgeeks.org/problems/combination-sum-ii-1664263832/1
class Solution:
    def uniqueCombinations(self, arr, target):
        arr = sorted(arr)
        res = []
        def go(i, rem, cur):
            if rem == 0:
                res.append(cur[:])
                return
            for j in range(i, len(arr)):
                if j > i and arr[j] == arr[j - 1]:
                    continue
                if arr[j] > rem:
                    break
                cur.append(arr[j])
                go(j + 1, rem - arr[j], cur)
                cur.pop()
        go(0, target, [])
        return res
