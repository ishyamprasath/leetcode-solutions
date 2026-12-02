class Solution:
    def subseqCount(self, txt, pat):
        m = len(pat)
        dp = [0] * (m + 1)
        dp[0] = 1
        for ch in txt:
            for j in range(m, 0, -1):
                if pat[j - 1] == ch:
                    dp[j] += dp[j - 1]
        return dp[m]
