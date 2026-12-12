class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        answer = []
        best = float('inf')
        for c in cost:
            best = min(best, c)
            answer.append(best)
        return answer
