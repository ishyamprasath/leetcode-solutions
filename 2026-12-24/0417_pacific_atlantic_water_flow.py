class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows, cols = len(heights), len(heights[0])

        def reach(border: set[tuple[int, int]]) -> set[tuple[int, int]]:
            visited = set(border)
            stack = list(border)
            while stack:
                row, col = stack.pop()
                for nr, nc in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                    if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited
                            and heights[nr][nc] >= heights[row][col]):
                        visited.add((nr, nc))
                        stack.append((nr, nc))
            return visited

        pacific = {(0, col) for col in range(cols)} | {(row, 0) for row in range(rows)}
        atlantic = {(rows - 1, col) for col in range(cols)} | {(row, cols - 1) for row in range(rows)}
        return [list(cell) for cell in reach(pacific) & reach(atlantic)]
