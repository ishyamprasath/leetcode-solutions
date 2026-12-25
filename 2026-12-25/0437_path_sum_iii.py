from collections import defaultdict

class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        counts = defaultdict(int, {0: 1})

        def visit(node, prefix):
            if node is None:
                return 0
            prefix += node.val
            paths = counts.get(prefix - targetSum, 0)
            counts[prefix] += 1
            paths += visit(node.left, prefix) + visit(node.right, prefix)
            counts[prefix] -= 1
            return paths

        return visit(root, 0)
