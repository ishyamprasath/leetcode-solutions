class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        pos = 0
        count = 0
        for x in nums:
            pos += x
            if pos == 0:
                count += 1
        return count
