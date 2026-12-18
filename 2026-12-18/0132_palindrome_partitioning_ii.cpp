class Solution {
public:
    int minCut(string s) {
        int n = s.size();
        vector<int> cuts(n + 1);
        for (int i = 0; i <= n; ++i) cuts[i] = i - 1;
        for (int center = 0; center < n; ++center) {
            for (int parity = 0; parity < 2; ++parity) {
                int l = center, r = center + parity;
                while (l >= 0 && r < n && s[l] == s[r]) {
                    cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1);
                    --l;
                    ++r;
                }
            }
        }
        return cuts[n];
    }
};
