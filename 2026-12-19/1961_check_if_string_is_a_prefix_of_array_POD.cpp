class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        size_t matched = 0;
        for (const auto& word : words) {
            if (s.compare(matched, word.size(), word) != 0) return false;
            matched += word.size();
            if (matched == s.size()) return true;
        }
        return false;
    }
};
