class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        shot = float('-inf')
        arrows = 0
        for start, end in sorted(points, key=lambda pair: pair[1]):
            if start > shot:
                arrows += 1
                shot = end
        return arrows
