class Solution:
    def minCoins(self, coins: list[int], sum: int) -> int:
        INF = sum + 1
        dp = [0] + [INF] * sum
        for c in coins:
            for s in range(c, sum + 1):
                if dp[s - c] + 1 < dp[s]:
                    dp[s] = dp[s - c] + 1
        return dp[sum] if dp[sum] != INF else -1
