class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        rank = {x: i + 1 for i, x in enumerate(sorted(set(nums)))}
        tree = [0] * (len(rank) + 1)
        answer = []
        for x in reversed(nums):
            i = rank[x] - 1
            count = 0
            while i:
                count += tree[i]
                i -= i & -i
            answer.append(count)
            i = rank[x]
            while i < len(tree):
                tree[i] += 1
                i += i & -i
        return answer[::-1]
