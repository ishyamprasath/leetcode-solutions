class Solution:
    def tree2str(self, root: TreeNode | None) -> str:
        parts = []

        def write(node):
            parts.append(str(node.val))
            if node.left or node.right:
                parts.append('(')
                if node.left:
                    write(node.left)
                parts.append(')')
            if node.right:
                parts.append('(')
                write(node.right)
                parts.append(')')

        if root:
            write(root)
        return ''.join(parts)
