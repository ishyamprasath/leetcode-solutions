from math import gcd


class Solution:
    def countBeautifulPairs(self, nums: List[int]) -> int:
        count = 0
        n = len(nums)
        for i in range(n):
            first = int(str(nums[i])[0])
            for j in range(i + 1, n):
                if gcd(first, nums[j] % 10) == 1:
                    count += 1
        return count
