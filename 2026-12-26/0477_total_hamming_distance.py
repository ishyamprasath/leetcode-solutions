class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:
        total = 0
        for bit in range(max(nums).bit_length()):
            ones = sum((value >> bit) & 1 for value in nums)
            total += ones * (len(nums) - ones)
        return total
