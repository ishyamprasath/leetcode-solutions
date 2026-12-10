class Solution:
    def minBitwiseArray(self, nums: List[int]) -> List[int]:
        result = []
        for num in nums:
            if num % 2 == 0:
                result.append(-1)
                continue
            trailing_ones = 0
            while (num >> trailing_ones) & 1:
                trailing_ones += 1
            result.append(num - (1 << (trailing_ones - 1)))
        return result
