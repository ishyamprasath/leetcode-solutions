class Solution:
    def averageOfLevels(self, root: TreeNode) -> list[float]:
        level = [root]
        answer = []
        while level:
            answer.append(sum(node.val for node in level) / len(level))
            level = [child for node in level for child in (node.left, node.right) if child]
        return answer
