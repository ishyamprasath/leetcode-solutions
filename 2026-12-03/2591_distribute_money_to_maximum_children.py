class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1
        # Give $1 to every child first so the minimum is met.
        money -= children
        # Each child who ends with $8 needs $7 more.
        eights = min(children, money // 7)
        leftover = money - 7 * eights
        rest = children - eights
        if rest == 0:
            # Extra money would have to go to a child who already has $8.
            if leftover:
                eights -= 1
        elif rest == 1 and leftover == 3:
            # The only remaining child would receive exactly $4, which is forbidden.
            eights -= 1
        return eights
