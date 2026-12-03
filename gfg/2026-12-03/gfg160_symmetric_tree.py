# GFG 160: https://www.geeksforgeeks.org/problems/symmetric-tree/1
class Solution:
    def isSymmetric(self, root):
        def mirror(a, b):
            if not a or not b:
                return a is b
            return a.data == b.data and mirror(a.left, b.right) and mirror(a.right, b.left)
        return mirror(root.left, root.right) if root else True
