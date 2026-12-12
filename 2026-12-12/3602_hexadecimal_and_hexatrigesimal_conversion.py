class Solution:
    def concatHex36(self, n: int) -> str:
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        def to_base(x, b):
            out = ""
            while x:
                out = digits[x % b] + out
                x //= b
            return out or "0"
        return to_base(n * n, 16) + to_base(n ** 3, 36)
