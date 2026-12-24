from collections import Counter

class Solution:
    def originalDigits(self, s: str) -> str:
        letters = Counter(s)
        counts = [0] * 10
        for digit, unique, word in (
            (0, "z", "zero"), (2, "w", "two"), (4, "u", "four"),
            (6, "x", "six"), (8, "g", "eight"), (1, "o", "one"),
            (3, "h", "three"), (5, "f", "five"), (7, "s", "seven"),
            (9, "i", "nine"),
        ):
            copies = letters[unique]
            counts[digit] = copies
            for char in word:
                letters[char] -= copies
        return "".join(str(digit) * copies for digit, copies in enumerate(counts))
