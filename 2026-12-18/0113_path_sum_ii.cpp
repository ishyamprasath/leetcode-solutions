class Solution {
public:
    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        vector<vector<int>> result;
        vector<int> path;
        auto search = [&](auto&& self, TreeNode* node, int remaining) -> void {
            if (!node) return;
            path.push_back(node->val);
            remaining -= node->val;
            if (!node->left && !node->right && remaining == 0) result.push_back(path);
            self(self, node->left, remaining);
            self(self, node->right, remaining);
            path.pop_back();
        };
        search(search, root, targetSum);
        return result;
    }
};
