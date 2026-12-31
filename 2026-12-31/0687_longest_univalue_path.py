class Solution:
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        longest = 0

        def descend(node):
            nonlocal longest
            if node is None:
                return 0
            left = descend(node.left)
            right = descend(node.right)
            left = left + 1 if node.left and node.left.val == node.val else 0
            right = right + 1 if node.right and node.right.val == node.val else 0
            longest = max(longest, left + right)
            return max(left, right)

        descend(root)
        return longest
