class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        order = []
        for r, row in enumerate(grid):
            order.extend(row if r % 2 == 0 else row[::-1])
        return order[::2]
