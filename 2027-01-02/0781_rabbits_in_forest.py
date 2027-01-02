class Solution:
    def numRabbits(self, answers):
        from collections import Counter
        total = 0
        for answer, count in Counter(answers).items():
            size = answer + 1
            total += (count + size - 1) // size * size
        return total
