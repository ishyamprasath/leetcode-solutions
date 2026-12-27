class Solution:
    def getMinimumDifference(self, root: TreeNode) -> int:
        stack = []
        previous = None
        best = float('inf')
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            if previous is not None:
                best = min(best, root.val - previous)
            previous = root.val
            root = root.right
        return best
