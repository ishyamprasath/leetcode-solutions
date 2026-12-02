class Solution:
    def groupShiftedString(self, arr):
        g = {}
        for w in arr:
            key = tuple((ord(ch) - ord(w[0])) % 26 for ch in w)
            g.setdefault(key, []).append(w)
        return list(g.values())
