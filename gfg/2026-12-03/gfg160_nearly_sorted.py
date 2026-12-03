# GFG 160: https://www.geeksforgeeks.org/problems/nearly-sorted-1587115620/1
import heapq
class Solution:
    def nearlySorted(self, arr, k):
        h = arr[:k + 1]
        heapq.heapify(h)
        pos = 0
        for x in arr[k + 1:]:
            arr[pos] = heapq.heapreplace(h, x)
            pos += 1
        while h:
            arr[pos] = heapq.heappop(h)
            pos += 1
