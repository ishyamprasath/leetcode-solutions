class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first = {0: -1}
        balance = best = 0
        for index, value in enumerate(nums):
            balance += 1 if value else -1
            best = max(best, index - first.setdefault(balance, index))
        return best
