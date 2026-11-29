class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        counts = Counter(nums)
        pairs = sum(c // 2 for c in counts.values())
        return [pairs, len(nums) - 2 * pairs]
