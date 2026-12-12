class Solution:
    def generateTag(self, caption: str) -> str:
        words = caption.split()
        parts = []
        for i, w in enumerate(words):
            w = "".join(c for c in w if c.isalpha()).lower()
            parts.append(w if i == 0 else w.capitalize())
        return ("#" + "".join(parts))[:100]
