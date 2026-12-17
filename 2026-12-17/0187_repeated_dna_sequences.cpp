class Solution {
public:
    vector<string> findRepeatedDnaSequences(string s) {
        unordered_map<string, int> freq;
        vector<string> result;
        for (int i = 0; i + 10 <= s.size(); ++i) {
            string part = s.substr(i, 10);
            if (++freq[part] == 2) result.push_back(part);
        }
        return result;
    }
};
