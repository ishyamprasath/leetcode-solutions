class Solution:
    def wordBreak(self, dict: list[str], s: str) -> list[str]:
        words = set(dict)
        n = len(s)
        memo = {}
        def go(i):
            if i == n:
                return [""]
            if i in memo:
                return memo[i]
            res = []
            for j in range(i + 1, min(n, i + 15) + 1):
                w = s[i:j]
                if w in words:
                    for rest in go(j):
                        res.append(w if rest == "" else w + " " + rest)
            memo[i] = res
            return res
        return go(0)
