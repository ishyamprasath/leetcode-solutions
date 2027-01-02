class Solution:
    def nextGreatestLetter(self, letters, target):
        from bisect import bisect_right
        return letters[bisect_right(letters, target) % len(letters)]
