from functools import cache

class Solution:
    def shoppingOffers(self, price: list[int], special: list[list[int]], needs: list[int]) -> int:
        offers = [(row[:-1], row[-1]) for row in special
                  if row[-1] < sum(a * b for a, b in zip(row, price))]

        @cache
        def solve(remaining):
            best = sum(a * b for a, b in zip(remaining, price))
            for quantities, cost in offers:
                rest = tuple(a - b for a, b in zip(remaining, quantities))
                if min(rest) >= 0:
                    best = min(best, cost + solve(rest))
            return best

        return solve(tuple(needs))
