from fractions import Fraction

class Solution:
    def judgePoint24(self, cards: list[int]) -> bool:
        def solve(values):
            if len(values) == 1:
                return values[0] == 24
            for i, a in enumerate(values):
                for j in range(i + 1, len(values)):
                    b = values[j]
                    rest = [value for k, value in enumerate(values) if k not in (i, j)]
                    choices = {a + b, a - b, b - a, a * b}
                    if b:
                        choices.add(a / b)
                    if a:
                        choices.add(b / a)
                    if any(solve(rest + [result]) for result in choices):
                        return True
            return False

        return solve(list(map(Fraction, cards)))
