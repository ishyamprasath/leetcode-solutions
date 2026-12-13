class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        present = set(nums)
        total, n = sum(nums), len(nums)
        x = 1
        while x * n <= total or x in present:
            x += 1
        return x
