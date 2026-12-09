class Solution:
    def minimumChairs(self, s: str) -> int:
        current = best = 0
        for c in s:
            current += 1 if c == "E" else -1
            best = max(best, current)
        return best
