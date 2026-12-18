class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> result;
        int n = nums.size();
        for (int a = 0; a + 3 < n; ++a) {
            if (a && nums[a] == nums[a - 1]) continue;
            for (int b = a + 1; b + 2 < n; ++b) {
                if (b > a + 1 && nums[b] == nums[b - 1]) continue;
                int left = b + 1, right = n - 1;
                while (left < right) {
                    long long sum = 0LL + nums[a] + nums[b] + nums[left] + nums[right];
                    if (sum < target) ++left;
                    else if (sum > target) --right;
                    else {
                        result.push_back({nums[a], nums[b], nums[left], nums[right]});
                        int value = nums[left];
                        while (left < right && nums[left] == value) ++left;
                        --right;
                    }
                }
            }
        }
        return result;
    }
};
