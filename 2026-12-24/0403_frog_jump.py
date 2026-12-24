class Solution:
    def canCross(self, stones: list[int]) -> bool:
        jumps = {stone: set() for stone in stones}
        jumps[0].add(0)
        for stone in stones:
            for previous in jumps[stone]:
                for step in (previous - 1, previous, previous + 1):
                    if step > 0 and stone + step in jumps:
                        jumps[stone + step].add(step)
        return bool(jumps[stones[-1]])
