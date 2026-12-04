class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        best_row, best_count = 0, -1
        for i, row in enumerate(mat):
            count = sum(row)
            if count > best_count:
                best_row, best_count = i, count
        return [best_row, best_count]
