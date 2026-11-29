class Solution:
    def countAsterisks(self, s: str) -> int:
        # segments at even indices are outside any pair of bars
        return sum(part.count("*") for part in s.split("|")[::2])
