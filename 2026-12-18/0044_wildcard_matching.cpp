class Solution {
public:
    bool isMatch(string s, string p) {
        vector<bool> dp(s.size() + 1);
        dp[0] = true;
        for (char pattern : p) {
            if (pattern == '*') {
                for (int j = 1; j <= s.size(); ++j) dp[j] = dp[j] || dp[j - 1];
            } else {
                for (int j = s.size(); j > 0; --j)
                    dp[j] = dp[j - 1] && (pattern == '?' || pattern == s[j - 1]);
                dp[0] = false;
            }
        }
        return dp.back();
    }
};
