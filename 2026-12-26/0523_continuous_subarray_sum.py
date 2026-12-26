class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        first = {0: -1}
        remainder = 0
        for index, value in enumerate(nums):
            remainder = (remainder + value) % k
            earliest = first.setdefault(remainder, index)
            if index - earliest >= 2:
                return True
        return False
