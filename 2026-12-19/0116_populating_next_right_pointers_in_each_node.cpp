class Solution {
public:
    Node* connect(Node* root) {
        for (auto level = root; level && level->left; level = level->left) {
            for (auto node = level; node; node = node->next) {
                node->left->next = node->right;
                if (node->next) node->right->next = node->next->left;
            }
        }
        return root;
    }
};
