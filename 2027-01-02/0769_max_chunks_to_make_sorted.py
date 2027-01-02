class Solution:
    def maxChunksToSorted(self, arr):
        highest = chunks = 0
        for i, value in enumerate(arr):
            highest = max(highest, value)
            if highest == i:
                chunks += 1
        return chunks
