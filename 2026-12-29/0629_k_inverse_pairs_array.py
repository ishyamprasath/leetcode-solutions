class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        ways = [1] + [0] * k
        for size in range(1, n + 1):
            next_ways = [0] * (k + 1)
            window = 0
            for count in range(min(k, size * (size - 1) // 2) + 1):
                window += ways[count]
                if count >= size:
                    window -= ways[count - size]
                next_ways[count] = window % mod
            ways = next_ways
        return ways[k]
