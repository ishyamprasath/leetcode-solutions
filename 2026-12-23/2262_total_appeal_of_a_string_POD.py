class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ending_here = total = 0
        for i, letter in enumerate(s):
            ending_here += i - last.get(letter, -1)
            last[letter] = i
            total += ending_here
        return total
