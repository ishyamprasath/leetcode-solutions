class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size(), best = 1, left = 0;
        vector<int> right(n + 1);
        for (int i = n - 1; i >= 0; --i)
            right[i] = 1 + (i + 1 < n && nums[i] <= nums[i + 1] ? right[i + 1] : 0);
        for (int i = 0; i < n; ++i) {
            int r = right[i + 1];
            int len = i && r && nums[i - 1] > nums[i + 1] ? max(left, r) : left + r;
            best = max(best, len + 1);
            left = i && nums[i - 1] <= nums[i] ? left + 1 : 1;
        }
        return best;
    }
};
