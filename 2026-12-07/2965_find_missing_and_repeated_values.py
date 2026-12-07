class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        seen = set()
        repeated = -1
        for row in grid:
            for v in row:
                if v in seen:
                    repeated = v
                seen.add(v)
        missing = next(v for v in range(1, n * n + 1) if v not in seen)
        return [repeated, missing]
