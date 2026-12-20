class Solution {
public:
    int maxCoins(vector<int>& nums) {
        vector<int> values{1};
        values.insert(values.end(), nums.begin(), nums.end());
        values.push_back(1);
        int n = values.size();
        vector<vector<int>> best(n, vector<int>(n));
        for (int gap = 2; gap < n; ++gap)
            for (int l = 0, r = gap; r < n; ++l, ++r)
                for (int k = l + 1; k < r; ++k)
                    best[l][r] = max(best[l][r], best[l][k] + best[k][r] + values[l] * values[k] * values[r]);
        return best[0][n - 1];
    }
};
