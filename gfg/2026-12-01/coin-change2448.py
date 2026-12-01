class Solution:
    def count(self, coins: list[int], sum: int) -> int:
        ways = [0] * (sum + 1)
        ways[0] = 1
        for c in coins:
            for s in range(c, sum + 1):
                ways[s] += ways[s - c]
        return ways[sum]
