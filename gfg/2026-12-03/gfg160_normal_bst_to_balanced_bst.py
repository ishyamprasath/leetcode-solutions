# GFG 160: https://www.geeksforgeeks.org/problems/normal-bst-to-balanced-bst/1
class Solution:
    def balanceBST(self, root):
        nodes = []
        def inorder(n):
            if n:
                inorder(n.left)
                nodes.append(n)
                inorder(n.right)
        inorder(root)
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            n = nodes[mid]
            n.left = build(lo, mid - 1)
            n.right = build(mid + 1, hi)
            return n
        return build(0, len(nodes) - 1)
