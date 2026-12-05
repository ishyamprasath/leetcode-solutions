class Solution:
    def finalString(self, s: str) -> str:
        chars = []
        for ch in s:
            if ch == "i":
                chars.reverse()
            else:
                chars.append(ch)
        return "".join(chars)
