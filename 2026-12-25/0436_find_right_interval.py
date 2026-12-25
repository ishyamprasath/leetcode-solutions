from bisect import bisect_left

class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        ordered = sorted((start, index) for index, (start, _) in enumerate(intervals))
        answer = []
        for _, end in intervals:
            pos = bisect_left(ordered, (end, -1))
            answer.append(ordered[pos][1] if pos < len(ordered) else -1)
        return answer
