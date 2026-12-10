class Solution:
    def countValidSelections(self, nums: List[int]) -> int:
        total = sum(nums)
        left = 0
        count = 0
        for num in nums:
            if num == 0:
                right = total - left
                if left == right:
                    count += 2
                elif abs(left - right) == 1:
                    count += 1
            left += num
        return count
