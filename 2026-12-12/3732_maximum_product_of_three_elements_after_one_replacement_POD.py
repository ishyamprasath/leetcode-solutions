class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Replace one element with +/-10^5 so the sign makes the product positive;
        # the best pair to keep is the two largest absolute values.
        a, b = sorted((abs(x) for x in nums), reverse=True)[:2]
        return a * b * 100000
