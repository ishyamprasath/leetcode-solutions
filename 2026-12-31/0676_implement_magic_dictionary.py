from collections import defaultdict

class MagicDictionary:
    def __init__(self):
        self.patterns = defaultdict(set)

    def buildDict(self, dictionary: list[str]) -> None:
        for word in dictionary:
            for i, char in enumerate(word):
                self.patterns[word[:i] + '*' + word[i + 1:]].add(char)

    def search(self, searchWord: str) -> bool:
        for i, char in enumerate(searchWord):
            key = searchWord[:i] + '*' + searchWord[i + 1:]
            letters = self.patterns.get(key, ())
            if len(letters) > (char in letters):
                return True
        return False
