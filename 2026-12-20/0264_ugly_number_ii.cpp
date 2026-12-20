class Solution {
public:
    int nthUglyNumber(int n) {
        vector<int> values(n, 1);
        int a = 0, b = 0, c = 0;
        for (int i = 1; i < n; ++i) {
            long long x = 2LL * values[a], y = 3LL * values[b], z = 5LL * values[c];
            values[i] = min({x, y, z});
            if (values[i] == x) ++a;
            if (values[i] == y) ++b;
            if (values[i] == z) ++c;
        }
        return values.back();
    }
};
