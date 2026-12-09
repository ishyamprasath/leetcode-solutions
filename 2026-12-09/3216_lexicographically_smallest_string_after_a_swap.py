class Solution:
    def getSmallestString(self, s: str) -> str:
        chars = list(s)
        for i in range(len(chars) - 1):
            a, b = int(chars[i]), int(chars[i + 1])
            if a % 2 == b % 2 and a > b:
                chars[i], chars[i + 1] = chars[i + 1], chars[i]
                break
        return "".join(chars)
