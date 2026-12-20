class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> count;
        for (int x : nums) ++count[x];
        vector<vector<int>> buckets(nums.size() + 1);
        for (auto [x, frequency] : count) buckets[frequency].push_back(x);
        vector<int> result;
        for (int i = nums.size(); i > 0 && k; --i)
            for (int x : buckets[i]) {
                result.push_back(x);
                if (--k == 0) break;
            }
        return result;
    }
};
