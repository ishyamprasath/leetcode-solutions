class Solution {
    int subtreeSum(TreeNode* node, int& tilt) {
        if (!node) return 0;
        int left = subtreeSum(node->left, tilt);
        int right = subtreeSum(node->right, tilt);
        tilt += abs(left - right);
        return left + right + node->val;
    }
public:
    int findTilt(TreeNode* root) {
        int tilt = 0;
        subtreeSum(root, tilt);
        return tilt;
    }
};
