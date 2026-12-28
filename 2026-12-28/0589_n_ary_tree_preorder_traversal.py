class Solution:
    def preorder(self, root: 'Node') -> list[int]:
        values = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            values.append(node.val)
            stack.extend(reversed(node.children or []))
        return values
