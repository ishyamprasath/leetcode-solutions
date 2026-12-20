class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) {
        unsigned diff = 0;
        for (int x : nums) diff ^= x;
        unsigned bit = diff & -diff;
        int a = 0, b = 0;
        for (int x : nums) {
            if (x & bit) a ^= x;
            else b ^= x;
        }
        return {a, b};
    }
};
