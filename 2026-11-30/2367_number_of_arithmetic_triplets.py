class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        values = set(nums)
        return sum(1 for x in nums if x + diff in values and x + 2 * diff in values)
