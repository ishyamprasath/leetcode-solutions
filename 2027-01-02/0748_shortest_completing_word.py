class Solution:
    def shortestCompletingWord(self, licensePlate, words):
        from collections import Counter
        required = Counter(c.lower() for c in licensePlate if c.isalpha())
        return min((word for word in words if required <= Counter(word)), key=len)
