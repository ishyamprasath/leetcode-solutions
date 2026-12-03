# GFG 160: https://www.geeksforgeeks.org/problems/distribute-candies-in-a-binary-tree/1
class Solution:
    def distCandy(self, root):
        moves = 0
        def go(n):
            nonlocal moves
            if not n:
                return 0
            l = go(n.left)
            r = go(n.right)
            moves += abs(l) + abs(r)
            return n.data + l + r - 1
        go(root)
        return moves
