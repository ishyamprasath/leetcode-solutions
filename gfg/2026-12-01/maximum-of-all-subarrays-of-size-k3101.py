from collections import deque


class Solution:
    def maxOfSubarrays(self, arr, k):
        dq = deque()
        result = []
        for i, x in enumerate(arr):
            while dq and arr[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if dq[0] <= i - k:
                dq.popleft()
            if i >= k - 1:
                result.append(arr[dq[0]])
        return result
