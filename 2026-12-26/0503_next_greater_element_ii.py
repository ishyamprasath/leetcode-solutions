class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        size = len(nums)
        result = [-1] * size
        pending = []
        for offset in range(2 * size):
            index = offset % size
            while pending and nums[pending[-1]] < nums[index]:
                result[pending.pop()] = nums[index]
            if offset < size:
                pending.append(index)
        return result
