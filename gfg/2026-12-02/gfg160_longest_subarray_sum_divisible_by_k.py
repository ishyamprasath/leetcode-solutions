class Solution:
    def longestSubarrayDivK(self, arr, k):
        first = {0: -1}; s = 0; best = 0
        for i, x in enumerate(arr):
            s = (s + x) % k
            if s in first: best = max(best, i - first[s])
            else: first[s] = i
        return best
