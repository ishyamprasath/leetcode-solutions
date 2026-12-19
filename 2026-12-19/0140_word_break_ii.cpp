class Solution {
public:
    vector<string> wordBreak(string s, vector<string>& wordDict) {
        int n = s.size();
        vector<vector<string>> sentences(n + 1);
        sentences[n].push_back("");
        for (int i = n - 1; i >= 0; --i) {
            for (const auto& word : wordDict) {
                if (s.compare(i, word.size(), word) != 0) continue;
                for (const auto& suffix : sentences[i + word.size()])
                    sentences[i].push_back(suffix.empty() ? word : word + " " + suffix);
            }
        }
        return sentences[0];
    }
};
