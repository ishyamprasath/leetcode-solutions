class Solution {
public:
    vector<vector<string>> findLadders(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> dictionary(wordList.begin(), wordList.end());
        if (!dictionary.count(endWord)) return {};
        dictionary.erase(beginWord);
        unordered_map<string, vector<string>> parents;
        vector<string> level{beginWord};
        while (!level.empty() && !parents.count(endWord)) {
            unordered_set<string> next;
            for (const auto& word : level) {
                string candidate = word;
                for (int i = 0; i < word.size(); ++i) {
                    for (char c = 'a'; c <= 'z'; ++c) {
                        candidate[i] = c;
                        if (dictionary.count(candidate)) {
                            parents[candidate].push_back(word);
                            next.insert(candidate);
                        }
                    }
                    candidate[i] = word[i];
                }
            }
            for (const auto& word : next) dictionary.erase(word);
            level.assign(next.begin(), next.end());
        }
        if (!parents.count(endWord)) return {};
        vector<vector<string>> result;
        vector<string> path{endWord};
        auto build = [&](auto&& self, const string& word) -> void {
            if (word == beginWord) {
                result.emplace_back(path.rbegin(), path.rend());
                return;
            }
            for (const auto& prev : parents.at(word)) {
                path.push_back(prev);
                self(self, prev);
                path.pop_back();
            }
        };
        build(build, endWord);
        return result;
    }
};
