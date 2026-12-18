class Solution {
public:
    vector<vector<string>> partition(string s) {
        vector<vector<string>> result;
        vector<string> path;
        auto search = [&](auto&& self, int start) -> void {
            if (start == s.size()) result.push_back(path);
            for (int end = start; end < s.size(); ++end) {
                int l = start, r = end;
                while (l < r && s[l] == s[r]) { ++l; --r; }
                if (l < r) continue;
                path.push_back(s.substr(start, end - start + 1));
                self(self, end + 1);
                path.pop_back();
            }
        };
        search(search, 0);
        return result;
    }
};
