# GFG 160: https://www.geeksforgeeks.org/problems/sum-of-xor-of-all-possible-subsets/1
class Solution:
    def subsetXORSum(self, arr):
        total = 0
        for x in arr:
            total |= x
        return total << (len(arr) - 1)
