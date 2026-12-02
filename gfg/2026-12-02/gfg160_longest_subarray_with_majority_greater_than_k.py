class Solution:
    def longestSubarray(self, arr, k):
        s = 0; first = {}; best = 0
        for i, x in enumerate(arr):
            s += 1 if x > k else -1
            if s > 0: best = i + 1
            else:
                if s not in first: first[s] = i
                if s-1 in first: best = max(best, i - first[s-1])
        return best
