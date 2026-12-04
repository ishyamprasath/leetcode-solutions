class Solution:
    def isWinner(self, player1: List[int], player2: List[int]) -> int:
        def score(pins: List[int]) -> int:
            total = 0
            for i, x in enumerate(pins):
                if (i >= 1 and pins[i - 1] == 10) or (i >= 2 and pins[i - 2] == 10):
                    total += 2 * x
                else:
                    total += x
            return total

        a, b = score(player1), score(player2)
        if a > b:
            return 1
        if b > a:
            return 2
        return 0
