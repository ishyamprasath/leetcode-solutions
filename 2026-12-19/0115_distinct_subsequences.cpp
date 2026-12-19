class Solution {
public:
    int numDistinct(string s, string t) {
        vector<unsigned int> count(t.size() + 1);
        count[0] = 1;
        for (char c : s)
            for (int j = t.size(); j > 0; --j)
                if (t[j - 1] == c) count[j] += count[j - 1];
        return count.back();
    }
};
