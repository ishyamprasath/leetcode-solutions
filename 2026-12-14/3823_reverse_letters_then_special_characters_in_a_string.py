class Solution:
    def reverseByType(self, s: str) -> str:
        letters = [ch for ch in s if ch.islower()]
        specials = [ch for ch in s if not ch.islower()]
        res = []
        for ch in s:
            res.append(letters.pop() if ch.islower() else specials.pop())
        return "".join(res)
