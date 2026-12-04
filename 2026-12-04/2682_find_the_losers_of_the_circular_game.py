class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        seen = set()
        pos, turn = 0, 1
        while pos not in seen:
            seen.add(pos)
            pos = (pos + turn * k) % n
            turn += 1
        return [i + 1 for i in range(n) if i not in seen]
