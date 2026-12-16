class Solution {
public:
    vector<int> grayCode(int n) {
        vector<int> codes(1 << n);
        for (int i = 0; i < codes.size(); ++i) codes[i] = i ^ (i >> 1);
        return codes;
    }
};
