from typing import List


class Solution:
    def similarPairs(self, words: List[str]) -> int:
        seen = {}
        pairs = 0
        for w in words:
            key = frozenset(w)
            pairs += seen.get(key, 0)
            seen[key] = seen.get(key, 0) + 1
        return pairs
