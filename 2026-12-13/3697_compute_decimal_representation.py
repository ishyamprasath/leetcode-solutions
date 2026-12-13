class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        digits = str(n)
        size = len(digits)
        return [int(d) * 10 ** (size - 1 - i) for i, d in enumerate(digits) if d != "0"]
