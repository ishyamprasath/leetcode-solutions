class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        end = float('-inf')
        length = 0
        for start, finish in sorted(pairs, key=lambda pair: pair[1]):
            if start > end:
                length += 1
                end = finish
        return length
