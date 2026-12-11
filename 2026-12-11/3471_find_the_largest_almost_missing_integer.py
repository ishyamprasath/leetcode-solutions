class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = Counter()
        for i in range(n - k + 1):
            for x in set(nums[i:i + k]):
                count[x] += 1
        candidates = [x for x, c in count.items() if c == 1]
        return max(candidates) if candidates else -1
