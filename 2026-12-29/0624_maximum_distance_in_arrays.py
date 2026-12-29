class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        low, high = arrays[0][0], arrays[0][-1]
        answer = 0
        for row in arrays[1:]:
            answer = max(answer, row[-1] - low, high - row[0])
            low = min(low, row[0])
            high = max(high, row[-1])
        return answer
