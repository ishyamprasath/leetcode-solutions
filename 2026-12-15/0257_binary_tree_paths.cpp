class Solution {
    void visit(TreeNode* node, string path, vector<string>& paths) {
        if (!node) return;
        if (!path.empty()) path += "->";
        path += to_string(node->val);
        if (!node->left && !node->right) paths.push_back(path);
        if (node->left) visit(node->left, path, paths);
        if (node->right) visit(node->right, path, paths);
    }
public:
    vector<string> binaryTreePaths(TreeNode* root) {
        vector<string> paths;
        visit(root, "", paths);
        return paths;
    }
};
