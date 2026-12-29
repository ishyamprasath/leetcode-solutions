class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        nums.sort()
        count = 0
        for end in range(2, len(nums)):
            left, right = 0, end - 1
            while left < right:
                if nums[left] + nums[right] > nums[end]:
                    count += right - left
                    right -= 1
                else:
                    left += 1
        return count
