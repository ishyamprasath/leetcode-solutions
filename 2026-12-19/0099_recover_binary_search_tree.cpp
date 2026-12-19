class Solution {
public:
    void recoverTree(TreeNode* root) {
        TreeNode *prev = nullptr, *first = nullptr, *second = nullptr;
        auto visit = [&](auto&& self, TreeNode* node) -> void {
            if (!node) return;
            self(self, node->left);
            if (prev && prev->val > node->val) {
                if (!first) first = prev;
                second = node;
            }
            prev = node;
            self(self, node->right);
        };
        visit(visit, root);
        swap(first->val, second->val);
    }
};
