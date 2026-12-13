from collections import Counter


class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        freq = Counter(s)
        groups = {}
        for ch, k in freq.items():
            groups.setdefault(k, []).append(ch)
        best = max(groups, key=lambda k: (len(groups[k]), k))
        return "".join(groups[best])
