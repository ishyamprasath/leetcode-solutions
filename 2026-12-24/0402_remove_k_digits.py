class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        digits = []
        for digit in num:
            while k and digits and digits[-1] > digit:
                digits.pop()
                k -= 1
            digits.append(digit)
        if k:
            del digits[-k:]
        return "".join(digits).lstrip("0") or "0"
