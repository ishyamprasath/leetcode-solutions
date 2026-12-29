from heapq import heappop, heappush

class Solution:
    def scheduleCourse(self, courses: list[list[int]]) -> int:
        chosen = []
        elapsed = 0
        for duration, deadline in sorted(courses, key=lambda course: course[1]):
            heappush(chosen, -duration)
            elapsed += duration
            if elapsed > deadline:
                elapsed += heappop(chosen)
        return len(chosen)
