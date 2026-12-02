class Solution:
    def pairInSortedRotated(self, arr, target):
        seen = set()
        for x in arr:
            if target - x in seen: return True
            seen.add(x)
        return False
