from collections import Counter

class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        def solve(part: str) -> int:
            if len(part) < k:
                return 0
            for char, count in Counter(part).items():
                if count < k:
                    return max(map(solve, part.split(char)))
            return len(part)

        return solve(s)
