class Solution:
    def findColumnWidth(self, grid: List[List[int]]) -> List[int]:
        return [max(len(str(row[c])) for row in grid) for c in range(len(grid[0]))]
