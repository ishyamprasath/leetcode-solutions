# GFG 160: https://www.geeksforgeeks.org/problems/longest-valid-word-with-all-prefixes/1
class Solution:
    def longestValidWord(self, words):
        have = set(words)
        best = ""
        for w in words:
            if all(w[:i] in have for i in range(1, len(w))):
                if len(w) > len(best) or (len(w) == len(best) and w < best):
                    best = w
        return best
