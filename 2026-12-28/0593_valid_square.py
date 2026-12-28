from itertools import combinations

class Solution:
    def validSquare(self, p1: list[int], p2: list[int], p3: list[int], p4: list[int]) -> bool:
        distances = sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
                           for a, b in combinations((p1, p2, p3, p4), 2))
        side = distances[0]
        return side > 0 and distances == [side] * 4 + [2 * side] * 2
