class Solution:
    def addOneRow(self, root: TreeNode, val: int, depth: int) -> TreeNode:
        if depth == 1:
            return TreeNode(val, root)
        level = [root]
        for _ in range(depth - 2):
            level = [child for node in level for child in (node.left, node.right) if child]
        for node in level:
            node.left = TreeNode(val, node.left)
            node.right = TreeNode(val, None, node.right)
        return root
