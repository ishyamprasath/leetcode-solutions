class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        times = sorted(int(time[:2]) * 60 + int(time[3:]) for time in timePoints)
        best = 1440 + times[0] - times[-1]
        for earlier, later in zip(times, times[1:]):
            best = min(best, later - earlier)
        return best
