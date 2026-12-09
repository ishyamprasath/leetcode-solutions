class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        def build(first: int, second: int) -> int:
            counts = [first, second]
            row = 1
            while counts[(row - 1) % 2] >= row:
                counts[(row - 1) % 2] -= row
                row += 1
            return row - 1

        return max(build(red, blue), build(blue, red))
