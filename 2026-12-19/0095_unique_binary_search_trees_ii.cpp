class Solution {
public:
    vector<TreeNode*> generateTrees(int n) {
        auto trees = [&](auto&& self, int lo, int hi) -> vector<TreeNode*> {
            if (lo > hi) return {nullptr};
            vector<TreeNode*> result;
            for (int root = lo; root <= hi; ++root) {
                auto left = self(self, lo, root - 1);
                auto right = self(self, root + 1, hi);
                for (auto a : left) for (auto b : right) result.push_back(new TreeNode(root, a, b));
            }
            return result;
        };
        return trees(trees, 1, n);
    }
};
