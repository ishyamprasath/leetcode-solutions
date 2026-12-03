# GFG 160: https://www.geeksforgeeks.org/problems/total-hamming-distance/1
class Solution:
    def totHammingDist(self, arr):
        n = len(arr)
        total = 0
        for b in range(32):
            ones = sum((x >> b) & 1 for x in arr)
            total += ones * (n - ones)
        return total
