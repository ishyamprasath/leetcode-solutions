from collections import deque


class Solution:
    def longestSubarray(self, arr, x):
        max_dq, min_dq = deque(), deque()
        left = 0
        best_start, best_len = 0, 0
        for right, v in enumerate(arr):
            while max_dq and arr[max_dq[-1]] <= v:
                max_dq.pop()
            max_dq.append(right)
            while min_dq and arr[min_dq[-1]] >= v:
                min_dq.pop()
            min_dq.append(right)
            while arr[max_dq[0]] - arr[min_dq[0]] > x:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
            if right - left + 1 > best_len:
                best_start, best_len = left, right - left + 1
        return arr[best_start:best_start + best_len]
