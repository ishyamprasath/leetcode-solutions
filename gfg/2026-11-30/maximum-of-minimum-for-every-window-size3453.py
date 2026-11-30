class Solution:
    def maxOfMins(self, arr):
        n = len(arr)
        left = [-1] * n   # previous smaller index
        right = [n] * n   # next smaller index
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                right[stack.pop()] = i
            left[i] = stack[-1] if stack else -1
            stack.append(i)
        ans = [0] * (n + 1)
        for i in range(n):
            length = right[i] - left[i] - 1
            ans[length] = max(ans[length], arr[i])
        for k in range(n - 1, 0, -1):
            ans[k] = max(ans[k], ans[k + 1])
        return ans[1:]
