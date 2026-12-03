# GFG 160: https://www.geeksforgeeks.org/problems/meeting-rooms-iii/1
import heapq
class Solution:
    def mostBooked(self, n, meetings):
        free = list(range(n))
        busy = []
        cnt = [0] * n
        for s, e in sorted(meetings):
            while busy and busy[0][0] <= s:
                heapq.heappush(free, heapq.heappop(busy)[1])
            if free:
                r = heapq.heappop(free)
                heapq.heappush(busy, (e, r))
            else:
                t, r = heapq.heappop(busy)
                heapq.heappush(busy, (t + e - s, r))
            cnt[r] += 1
        return cnt.index(max(cnt))
