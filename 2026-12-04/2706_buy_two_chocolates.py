class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        a, b = sorted(prices)[:2]
        left = money - a - b
        return left if left >= 0 else money
