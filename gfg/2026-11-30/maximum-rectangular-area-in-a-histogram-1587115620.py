class Solution:
    def getMaxArea(self, arr):
        best = 0
        stack = []  # indices with increasing heights
        n = len(arr)
        for i in range(n + 1):
            height = arr[i] if i < n else 0
            while stack and arr[stack[-1]] >= height:
                h = arr[stack.pop()]
                left = stack[-1] if stack else -1
                best = max(best, h * (i - left - 1))
            stack.append(i)
        return best
