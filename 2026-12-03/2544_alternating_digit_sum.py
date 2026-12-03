


class Solution:
    def alternateDigitSum(self, n: int) -> int:
        total = 0
        for i, d in enumerate(str(n)):
            total += int(d) if i % 2 == 0 else -int(d)
        return total
