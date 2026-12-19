class Solution {
public:
    bool isScramble(string s1, string s2) {
        int n = s1.size();
        vector memo(n, vector(n, vector<int>(n + 1, -1)));
        auto search = [&](auto&& self, int a, int b, int len) -> bool {
            int& result = memo[a][b][len];
            if (result != -1) return result;
            if (s1.compare(a, len, s2, b, len) == 0) return result = 1;
            int count[26]{};
            for (int i = 0; i < len; ++i) {
                ++count[s1[a + i] - 'a'];
                --count[s2[b + i] - 'a'];
            }
            for (int x : count) if (x) return result = 0;
            for (int split = 1; split < len; ++split) {
                if (self(self, a, b, split) && self(self, a + split, b + split, len - split)) return result = 1;
                if (self(self, a, b + len - split, split) && self(self, a + split, b, len - split)) return result = 1;
            }
            return result = 0;
        };
        return search(search, 0, 0, n);
    }
};
