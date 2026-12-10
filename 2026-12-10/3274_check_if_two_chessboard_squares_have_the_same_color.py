class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        def color(sq: str) -> int:
            return (ord(sq[0]) - ord("a") + int(sq[1])) % 2

        return color(coordinate1) == color(coordinate2)
