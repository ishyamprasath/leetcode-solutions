# GFG 160: https://www.geeksforgeeks.org/problems/corona-vaccine--141631/1
class Solution:
    def supplyVaccine(self, root):
        kits = 0
        def go(n):
            nonlocal kits
            if not n:
                return 2
            a = go(n.left)
            b = go(n.right)
            if a == 0 or b == 0:
                kits += 1
                return 1
            if a == 1 or b == 1:
                return 2
            return 0
        if go(root) == 0:
            kits += 1
        return kits
