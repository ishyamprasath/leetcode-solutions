class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        best = [0] * (len(word2) + 1)
        for a in word1:
            diagonal = 0
            for j, b in enumerate(word2, 1):
                above = best[j]
                best[j] = diagonal + 1 if a == b else max(above, best[j - 1])
                diagonal = above
        return len(word1) + len(word2) - 2 * best[-1]
