from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        width = len(s1)
        needed = Counter(s1)
        window = Counter()
        for index, char in enumerate(s2):
            window[char] += 1
            if index >= width:
                window[s2[index - width]] -= 1
            if window == needed:
                return True
        return False
