from collections import Counter


class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        freq = Counter(str(n))
        return int(min(freq, key=lambda d: (freq[d], d)))
