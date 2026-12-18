class Solution {
public:
    int maximumGap(vector<int>& nums) {
        int n = nums.size();
        if (n < 2) return 0;
        auto [lo, hi] = minmax_element(nums.begin(), nums.end());
        int range = *hi - *lo;
        if (!range) return 0;
        int width = (range - 1) / (n - 1) + 1;
        vector<int> smallest(range / width + 1, INT_MAX), largest(smallest.size(), -1);
        for (int x : nums) {
            int bucket = (x - *lo) / width;
            smallest[bucket] = min(smallest[bucket], x);
            largest[bucket] = max(largest[bucket], x);
        }
        int previous = *lo, best = 0;
        for (int i = 0; i < smallest.size(); ++i) {
            if (largest[i] < 0) continue;
            best = max(best, smallest[i] - previous);
            previous = largest[i];
        }
        return best;
    }
};
