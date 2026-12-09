class NeighborSum:

    def __init__(self, grid: List[List[int]]):
        self.grid = grid
        self.n = len(grid)
        self.pos = {}
        for r in range(self.n):
            for c in range(self.n):
                self.pos[grid[r][c]] = (r, c)

    def _sum(self, value: int, deltas) -> int:
        r, c = self.pos[value]
        total = 0
        for dr, dc in deltas:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.n and 0 <= nc < self.n:
                total += self.grid[nr][nc]
        return total

    def adjacentSum(self, value: int) -> int:
        return self._sum(value, ((-1, 0), (1, 0), (0, -1), (0, 1)))

    def diagonalSum(self, value: int) -> int:
        return self._sum(value, ((-1, -1), (-1, 1), (1, -1), (1, 1)))
