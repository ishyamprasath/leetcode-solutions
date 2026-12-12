class Solution:
    def maxFreqSum(self, s: str) -> int:
        count = Counter(s)
        vowel = max((count[c] for c in count if c in "aeiou"), default=0)
        consonant = max((count[c] for c in count if c not in "aeiou"), default=0)
        return vowel + consonant
