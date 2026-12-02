from typing import List


class Solution:
    def deleteGreatestValue(self, grid: List[List[int]]) -> int:
        rows = [sorted(row) for row in grid]
        cols = len(rows[0])
        return sum(max(row[c] for row in rows) for c in range(cols))
