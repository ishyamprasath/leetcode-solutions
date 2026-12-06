class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        n = len(grid)
        for team in range(n):
            if sum(grid[team]) == n - 1:
                return team
        return -1
