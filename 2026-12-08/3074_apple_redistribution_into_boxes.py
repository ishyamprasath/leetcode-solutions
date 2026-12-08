class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        need = sum(apple)
        boxes = 0
        for c in sorted(capacity, reverse=True):
            need -= c
            boxes += 1
            if need <= 0:
                break
        return boxes
