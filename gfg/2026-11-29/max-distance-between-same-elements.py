class Solution:
    def maxDistance(self, arr):
        first = {}
        best = 0
        for i, x in enumerate(arr):
            if x in first:
                best = max(best, i - first[x])
            else:
                first[x] = i
        return best
