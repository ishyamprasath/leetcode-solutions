class Solution {
public:
    int numSquares(int n) {
        vector<int> best(n + 1, n);
        best[0] = 0;
        for (int i = 1; i <= n; ++i)
            for (int j = 1; j * j <= i; ++j)
                best[i] = min(best[i], 1 + best[i - j * j]);
        return best[n];
    }
};
