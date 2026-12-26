class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        best = [0] * len(s)
        for left in range(len(s) - 1, -1, -1):
            inner = 0
            best[left] = 1
            for right in range(left + 1, len(s)):
                previous = best[right]
                if s[left] == s[right]:
                    best[right] = inner + 2
                else:
                    best[right] = max(best[right], best[right - 1])
                inner = previous
        return best[-1]
