class Solution {
public:
    string shortestPalindrome(string s) {
        string reversed(s.rbegin(), s.rend());
        string joined = s + '#' + reversed;
        vector<int> prefix(joined.size());
        for (int i = 1; i < joined.size(); ++i) {
            int j = prefix[i - 1];
            while (j && joined[i] != joined[j]) j = prefix[j - 1];
            if (joined[i] == joined[j]) ++j;
            prefix[i] = j;
        }
        return reversed.substr(0, s.size() - prefix.back()) + s;
    }
};
