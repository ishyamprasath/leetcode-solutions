class Solution {
public:
    int rob(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];
        auto best = [&](int l, int r) {
            int prev = 0, cur = 0;
            for (int i = l; i < r; ++i) {
                int next = max(cur, prev + nums[i]);
                prev = cur;
                cur = next;
            }
            return cur;
        };
        return max(best(0, n-1), best(1, n));
    }
};
