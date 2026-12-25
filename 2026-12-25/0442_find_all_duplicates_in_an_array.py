class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        duplicates = []
        for value in nums:
            number = abs(value)
            index = number - 1
            if nums[index] < 0:
                duplicates.append(number)
            else:
                nums[index] = -nums[index]
        return duplicates
