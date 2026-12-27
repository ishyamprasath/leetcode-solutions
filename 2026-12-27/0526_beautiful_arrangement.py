from functools import cache

class Solution:
    def countArrangement(self, n: int) -> int:
        @cache
        def count(used):
            position = used.bit_count() + 1
            if position > n:
                return 1
            return sum(count(used | (1 << (value - 1))) for value in range(1, n + 1)
                       if not used & (1 << (value - 1))
                       and (position % value == 0 or value % position == 0))

        return count(0)
