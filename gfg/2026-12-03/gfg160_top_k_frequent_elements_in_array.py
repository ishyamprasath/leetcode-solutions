# GFG 160: https://www.geeksforgeeks.org/problems/top-k-frequent-elements-in-array/1
from collections import Counter
class Solution:
    def topKFreq(self, arr, k):
        c = Counter(arr)
        order = sorted(c, key=lambda x: (-c[x], -x))
        return order[:k]
