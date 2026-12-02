class Solution:
    def numOfSubset(self, arr):
        s = set(arr)
        return sum(1 for x in s if x-1 not in s)
