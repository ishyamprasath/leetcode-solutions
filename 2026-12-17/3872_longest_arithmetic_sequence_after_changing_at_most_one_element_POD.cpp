class Solution {
public:
    int longestArithmetic(vector<int>& nums) {
        int n = nums.size(), best = 3;
        vector<long long> d(n);
        for (int i = 1; i < n; ++i) d[i] = nums[i] - nums[i-1];
        vector<int> l(n, 2), r(n, 2);
        for (int i = 2; i < n; ++i)
            if (d[i] == d[i-1]) l[i] = l[i-1] + 1;
        for (int i = n-3; i >= 0; --i)
            if (d[i+1] == d[i+2]) r[i] = r[i+1] + 1;
        for (int i = 1; i < n-1; ++i) {
            best = max({best, l[i-1]+1, r[i+1]+1});
            long long gap = d[i] + d[i+1];
            if (gap % 2) continue;
            int a = i > 1 && d[i-1] == gap/2 ? l[i-1] : 1;
            int c = i+2 < n && d[i+2] == gap/2 ? r[i+1] : 1;
            best = max(best, a + c + 1);
        }
        return max({best, l[n-2]+1, r[1]+1});
    }
};
