from collections import defaultdict

class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        endings = [defaultdict(int) for _ in nums]
        answer = 0
        for right, value in enumerate(nums):
            for left in range(right):
                difference = value - nums[left]
                extendable = endings[left].get(difference, 0)
                answer += extendable
                endings[right][difference] += 1 + extendable
        return answer
