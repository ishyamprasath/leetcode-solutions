class Solution:
    def isInterleave(self, s1, s2, s3):
        n, m = len(s1), len(s2)
        if n + m != len(s3):
            return False
        dp = [False] * (m + 1)
        for i in range(n + 1):
            for j in range(m + 1):
                if i == 0 and j == 0:
                    dp[j] = True
                else:
                    ok = False
                    if i > 0 and dp[j] and s1[i - 1] == s3[i + j - 1]:
                        ok = True
                    if j > 0 and dp[j - 1] and s2[j - 1] == s3[i + j - 1]:
                        ok = True
                    dp[j] = ok
        return dp[m]
