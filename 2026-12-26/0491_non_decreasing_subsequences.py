class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        answer = []
        path = []

        def visit(start):
            if len(path) >= 2:
                answer.append(path.copy())
            used = set()
            for index in range(start, len(nums)):
                value = nums[index]
                if value in used or (path and value < path[-1]):
                    continue
                used.add(value)
                path.append(value)
                visit(index + 1)
                path.pop()

        visit(0)
        return answer
