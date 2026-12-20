class Solution {
public:
    int rob(TreeNode* root) {
        auto search = [&](auto&& self, TreeNode* node) -> pair<int, int> {
            if (!node) return {0, 0};
            auto [skipL, takeL] = self(self, node->left);
            auto [skipR, takeR] = self(self, node->right);
            return {max(skipL, takeL) + max(skipR, takeR), node->val + skipL + skipR};
        };
        auto [skip, take] = search(search, root);
        return max(skip, take);
    }
};
