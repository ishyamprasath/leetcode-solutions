class Solution {
public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> result(1);
        int previous = 0;
        for (int i = 0; i < nums.size(); ++i) {
            int start = i && nums[i] == nums[i - 1] ? previous : 0;
            previous = result.size();
            for (int j = start; j < previous; ++j) {
                result.push_back(result[j]);
                result.back().push_back(nums[i]);
            }
        }
        return result;
    }
};
