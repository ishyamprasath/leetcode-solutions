from typing import List


class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        element_sum = sum(nums)
        digit_sum = sum(int(d) for x in nums for d in str(x))
        return abs(element_sum - digit_sum)
