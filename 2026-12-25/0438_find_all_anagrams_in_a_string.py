from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        needed = Counter(p)
        width = len(p)
        missing = width
        answer = []
        for right, char in enumerate(s):
            if needed[char] > 0:
                missing -= 1
            needed[char] -= 1
            if right >= width:
                old = s[right - width]
                needed[old] += 1
                if needed[old] > 0:
                    missing += 1
            if missing == 0:
                answer.append(right - width + 1)
        return answer
