class Solution:
    def isValid(self, word: str) -> bool:
        if len(word) < 3 or not word.isalnum() or not word.isascii():
            return False
        vowels = set("aeiouAEIOU")
        has_vowel = any(c in vowels for c in word)
        has_consonant = any(c.isalpha() and c not in vowels for c in word)
        return has_vowel and has_consonant
