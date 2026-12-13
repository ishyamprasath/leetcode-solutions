class Solution:
    def scoreBalance(self, s: str) -> bool:
        scores = [ord(c) - ord("a") + 1 for c in s]
        total = sum(scores)
        left = 0
        for v in scores[:-1]:
            left += v
            if left * 2 == total:
                return True
        return False
