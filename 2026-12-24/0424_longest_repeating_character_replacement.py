from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = Counter()
        left = frequent = longest = 0
        for right, char in enumerate(s):
            counts[char] += 1
            frequent = max(frequent, counts[char])
            while right - left + 1 - frequent > k:
                counts[s[left]] -= 1
                left += 1
            longest = max(longest, right - left + 1)
        return longest
