class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        return sum(
            cell == "X"
            and (row == 0 or board[row - 1][col] == ".")
            and (col == 0 or board[row][col - 1] == ".")
            for row, cells in enumerate(board)
            for col, cell in enumerate(cells)
        )
