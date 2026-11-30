class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        counts = Counter(x for x in nums if x % 2 == 0)
        if not counts:
            return -1
        return min(counts, key=lambda x: (-counts[x], x))
