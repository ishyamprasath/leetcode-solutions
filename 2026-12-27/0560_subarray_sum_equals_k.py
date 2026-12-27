from collections import Counter

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        counts = Counter({0: 1})
        prefix = answer = 0
        for value in nums:
            prefix += value
            answer += counts[prefix - k]
            counts[prefix] += 1
        return answer
