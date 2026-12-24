class Solution:
    def findMaximumXOR(self, nums: list[int]) -> int:
        best = 0
        for bit in range(max(nums).bit_length() - 1, -1, -1):
            prefixes = {value >> bit for value in nums}
            candidate = (best << 1) | 1
            best = candidate if any((prefix ^ candidate) in prefixes for prefix in prefixes) else candidate - 1
        return best
