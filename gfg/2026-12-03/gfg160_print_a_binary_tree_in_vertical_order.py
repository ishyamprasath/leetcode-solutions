# GFG 160: https://www.geeksforgeeks.org/problems/print-a-binary-tree-in-vertical-order/1
from collections import deque
class Solution:
    def verticalOrder(self, root):
        cols = {}
        q = deque([(root, 0)])
        while q:
            n, c = q.popleft()
            cols.setdefault(c, []).append(n.data)
            if n.left:
                q.append((n.left, c - 1))
            if n.right:
                q.append((n.right, c + 1))
        return [cols[c] for c in sorted(cols)]
