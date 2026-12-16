class Solution {
public:
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());
        vector<vector<int>> result;
        vector<int> path;
        auto dfs = [&](auto&& self, int start, int left) -> void {
            if (!left) result.push_back(path);
            for (int i = start; i < candidates.size() && candidates[i] <= left; ++i) {
                if (i > start && candidates[i] == candidates[i - 1]) continue;
                path.push_back(candidates[i]);
                self(self, i + 1, left - candidates[i]);
                path.pop_back();
            }
        };
        dfs(dfs, 0, target);
        return result;
    }
};
