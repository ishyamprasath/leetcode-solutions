class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        seen = set()
        best = 0
        for index in range(len(nums)):
            length = 0
            while index not in seen:
                seen.add(index)
                length += 1
                index = nums[index]
            best = max(best, length)
        return best
