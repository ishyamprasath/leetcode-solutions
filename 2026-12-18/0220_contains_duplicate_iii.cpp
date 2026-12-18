class Solution {
public:
    bool containsNearbyAlmostDuplicate(vector<int>& nums, int indexDiff, int valueDiff) {
        set<long long> window;
        for (int i = 0; i < nums.size(); ++i) {
            long long x = nums[i];
            auto candidate = window.lower_bound(x - valueDiff);
            if (candidate != window.end() && *candidate <= x + valueDiff) return true;
            window.insert(x);
            if (i >= indexDiff) window.erase(nums[i - indexDiff]);
        }
        return false;
    }
};
