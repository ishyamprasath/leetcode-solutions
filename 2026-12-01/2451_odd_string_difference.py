from collections import Counter


class Solution:
    def oddString(self, words: list[str]) -> str:
        def diff(w):
            return tuple(ord(w[i + 1]) - ord(w[i]) for i in range(len(w) - 1))

        diffs = [diff(w) for w in words]
        counts = Counter(diffs)
        for w, d in zip(words, diffs):
            if counts[d] == 1:
                return w
        return ""
