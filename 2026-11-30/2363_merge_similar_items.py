class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        total = {}
        for value, weight in items1 + items2:
            total[value] = total.get(value, 0) + weight
        return [[v, total[v]] for v in sorted(total)]
