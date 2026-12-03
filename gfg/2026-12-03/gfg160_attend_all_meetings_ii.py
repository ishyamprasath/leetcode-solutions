# GFG 160: https://www.geeksforgeeks.org/problems/attend-all-meetings-ii/1
class Solution:
    def minMeetingRooms(self, start, end):
        s = sorted(start)
        e = sorted(end)
        rooms = best = j = 0
        for i in range(len(s)):
            while e[j] <= s[i]:
                j += 1
                rooms -= 1
            rooms += 1
            best = max(best, rooms)
        return best
