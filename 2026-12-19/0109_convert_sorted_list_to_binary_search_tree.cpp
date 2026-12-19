class Solution {
public:
    TreeNode* sortedListToBST(ListNode* head) {
        int size = 0;
        for (auto node = head; node; node = node->next) ++size;
        auto build = [&](auto&& self, int count) -> TreeNode* {
            if (!count) return nullptr;
            int half = count / 2;
            auto left = self(self, half);
            auto root = new TreeNode(head->val);
            head = head->next;
            root->left = left;
            root->right = self(self, count - half - 1);
            return root;
        };
        return build(build, size);
    }
};
