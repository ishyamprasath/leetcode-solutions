class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        for word in sorted(dictionary, key=lambda word: (-len(word), word)):
            letters = iter(s)
            if all(char in letters for char in word):
                return word
        return ''
