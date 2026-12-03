# GFG 160: https://www.geeksforgeeks.org/problems/next-greater-element/1
class Solution:
    def nextGreater(self, arr):
        n = len(arr)
        res = [-1] * n
        st = []
        for i in range(2 * n):
            x = arr[i % n]
            while st and arr[st[-1]] < x:
                res[st.pop()] = x
            if i < n:
                st.append(i)
        return res
