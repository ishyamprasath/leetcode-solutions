class Solution:
    def letterCasePermutation(self, s):
        words = ['']
        for char in s:
            choices = (char.lower(), char.upper()) if char.isalpha() else (char,)
            words = [word + choice for word in words for choice in choices]
        return words
