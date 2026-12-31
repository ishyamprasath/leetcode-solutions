class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first, second = edges[0]
        return first if first in edges[1] else second
