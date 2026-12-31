class Solution:
    def widthOfBinaryTree(self, root: TreeNode) -> int:
        level = [(root, 0)]
        width = 0
        while level:
            first = level[0][1]
            width = max(width, level[-1][1] - first + 1)
            following = []
            for node, position in level:
                position -= first
                if node.left:
                    following.append((node.left, 2 * position))
                if node.right:
                    following.append((node.right, 2 * position + 1))
            level = following
        return width
