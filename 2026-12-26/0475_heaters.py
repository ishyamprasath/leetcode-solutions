from bisect import bisect_left

class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
        ordered = sorted(heaters)
        radius = 0
        for house in houses:
            pos = bisect_left(ordered, house)
            left = house - ordered[pos - 1] if pos else float('inf')
            right = ordered[pos] - house if pos < len(ordered) else float('inf')
            radius = max(radius, min(left, right))
        return radius
