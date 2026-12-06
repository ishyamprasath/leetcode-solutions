class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        n = len(nums)
        target = sorted(nums)
        for shifts in range(n):
            if nums[n - shifts:] + nums[:n - shifts] == target:
                return shifts
        return -1
