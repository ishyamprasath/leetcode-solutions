class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        seen = []
        ans = []
        k = 0
        for x in nums:
            if x == -1:
                k += 1
                ans.append(seen[k - 1] if k <= len(seen) else -1)
            else:
                seen.insert(0, x)
                k = 0
        return ans
