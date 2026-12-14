class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        res = []
        for w in words:
            total = sum(weights[ord(ch) - ord("a")] for ch in w)
            res.append(chr(ord("z") - total % 26))
        return "".join(res)
