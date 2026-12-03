# GFG 160: https://www.geeksforgeeks.org/problems/rearrange-characters4649/1
from collections import Counter
class Solution:
    def canRearrange(self, s):
        return max(Counter(s).values()) <= (len(s) + 1) // 2
