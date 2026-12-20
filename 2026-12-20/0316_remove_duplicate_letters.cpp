class Solution {
public:
    string removeDuplicateLetters(string s) {
        int remaining[26]{};
        bool used[26]{};
        for (char c : s) ++remaining[c - 'a'];
        string result;
        for (char c : s) {
            --remaining[c - 'a'];
            if (used[c - 'a']) continue;
            while (!result.empty() && result.back() > c && remaining[result.back() - 'a']) {
                used[result.back() - 'a'] = false;
                result.pop_back();
            }
            result += c;
            used[c - 'a'] = true;
        }
        return result;
    }
};
