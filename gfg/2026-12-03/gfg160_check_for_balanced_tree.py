# GFG 160: https://www.geeksforgeeks.org/problems/check-for-balanced-tree/1
class Solution:
    def isBalanced(self, root):
        def h(n):
            if not n:
                return 0
            a = h(n.left)
            b = h(n.right)
            if a < 0 or b < 0 or abs(a - b) > 1:
                return -1
            return max(a, b) + 1
        return h(root) >= 0
