class Solution:
    def maxSum(self, nums: List[int]) -> int:
        best_by_digit = {}
        answer = -1
        for x in nums:
            d = max(str(x))
            if d in best_by_digit:
                answer = max(answer, best_by_digit[d] + x)
                best_by_digit[d] = max(best_by_digit[d], x)
            else:
                best_by_digit[d] = x
        return answer
