from collections import Counter

class Solution:
    def numberOfBoomerangs(self, points: list[list[int]]) -> int:
        answer = 0
        for x, y in points:
            distances = Counter((x - a) ** 2 + (y - b) ** 2 for a, b in points)
            answer += sum(count * (count - 1) for count in distances.values())
        return answer
