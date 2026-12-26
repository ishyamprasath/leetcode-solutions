class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        level = [root] if root else []
        result = []
        while level:
            result.append(max(node.val for node in level))
            level = [child for node in level for child in (node.left, node.right) if child]
        return result
