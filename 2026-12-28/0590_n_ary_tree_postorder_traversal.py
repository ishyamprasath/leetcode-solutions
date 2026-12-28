class Solution:
    def postorder(self, root: 'Node') -> list[int]:
        values = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            values.append(node.val)
            stack.extend(node.children or [])
        return values[::-1]
