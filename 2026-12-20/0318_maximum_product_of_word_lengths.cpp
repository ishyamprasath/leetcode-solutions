class Solution {
public:
    int maxProduct(vector<string>& words) {
        vector<unsigned> masks;
        for (const auto& word : words) {
            unsigned mask = 0;
            for (char c : word) mask |= 1u << (c - 'a');
            masks.push_back(mask);
        }
        size_t best = 0;
        for (int i = 0; i < words.size(); ++i)
            for (int j = 0; j < i; ++j)
                if (!(masks[i] & masks[j])) best = max(best, words[i].size() * words[j].size());
        return best;
    }
};
