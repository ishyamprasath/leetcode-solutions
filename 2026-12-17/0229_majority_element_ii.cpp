class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        unordered_map<int, int> count;
        vector<int> result;
        for (int x : nums)
            if (++count[x] == nums.size() / 3 + 1) result.push_back(x);
        return result;
    }
};
