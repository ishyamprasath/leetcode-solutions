class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        count = (len(b) + len(a) - 1) // len(a)
        repeated = a * count
        if b in repeated:
            return count
        return count + 1 if b in repeated + a else -1
