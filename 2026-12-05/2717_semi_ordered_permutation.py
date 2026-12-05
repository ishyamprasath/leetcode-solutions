class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        n = len(nums)
        i = nums.index(1)
        j = nums.index(n)
        moves = i + (n - 1 - j)
        if i > j:
            moves -= 1
        return moves
