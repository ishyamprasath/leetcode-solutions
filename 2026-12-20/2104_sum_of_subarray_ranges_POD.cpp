class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long total = 0;
        for (int left = 0; left < nums.size(); ++left) {
            int low = nums[left], high = low;
            for (int right = left + 1; right < nums.size(); ++right) {
                low = min(low, nums[right]);
                high = max(high, nums[right]);
                total += (long long)high - low;
            }
        }
        return total;
    }
};
