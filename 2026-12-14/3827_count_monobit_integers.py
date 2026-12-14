class Solution:
    def countMonobit(self, n: int) -> int:
        count = 1  # 0 is "0"
        k = 1
        while (1 << k) - 1 <= n:  # 1, 3, 7, 15, ... are all-ones
            count += 1
            k += 1
        return count
