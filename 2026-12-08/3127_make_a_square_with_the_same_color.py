class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        for i in range(2):
            for j in range(2):
                cells = [grid[i][j], grid[i][j + 1], grid[i + 1][j], grid[i + 1][j + 1]]
                black = cells.count("B")
                if black >= 3 or black <= 1:
                    return True
        return False
