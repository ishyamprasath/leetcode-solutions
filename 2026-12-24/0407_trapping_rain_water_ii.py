from heapq import heappop, heappush

class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        rows, cols = len(heightMap), len(heightMap[0])
        visited = set()
        boundary = []
        for row in range(rows):
            for col in range(cols):
                if row in (0, rows - 1) or col in (0, cols - 1):
                    visited.add((row, col))
                    heappush(boundary, (heightMap[row][col], row, col))
        water = 0
        while boundary:
            level, row, col = heappop(boundary)
            for nr, nc in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    height = heightMap[nr][nc]
                    water += max(0, level - height)
                    heappush(boundary, (max(level, height), nr, nc))
        return water
