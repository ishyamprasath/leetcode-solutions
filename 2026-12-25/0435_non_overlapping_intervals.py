class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        end = float('-inf')
        removed = 0
        for start, stop in sorted(intervals, key=lambda pair: pair[1]):
            if start < end:
                removed += 1
            else:
                end = stop
        return removed
