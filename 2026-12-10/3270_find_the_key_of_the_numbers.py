class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        a, b, c = f"{num1:04d}", f"{num2:04d}", f"{num3:04d}"
        key = "".join(min(a[i], b[i], c[i]) for i in range(4))
        return int(key)
