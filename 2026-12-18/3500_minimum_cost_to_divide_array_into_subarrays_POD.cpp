class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        vector<long long> sums(n + 1), weights(n + 1), dp(n + 1, LLONG_MAX);
        dp[0] = 0;
        for (int i = 1; i <= n; ++i) {
            sums[i] = sums[i - 1] + nums[i - 1];
            weights[i] = weights[i - 1] + cost[i - 1];
        }
        // Each segment start adds k to the coefficient of every later weight.
        for (int end = 1; end <= n; ++end) {
            for (int start = 0; start < end; ++start) {
                long long segment = sums[end] * (weights[end] - weights[start]);
                long long surcharge = k * (weights[n] - weights[start]);
                dp[end] = min(dp[end], dp[start] + segment + surcharge);
            }
        }
        return dp[n];
    }
};
