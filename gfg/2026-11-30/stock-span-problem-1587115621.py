class Solution:
    def calculateSpan(self, arr):
        spans = []
        stack = []  # indices with strictly decreasing prices
        for i, price in enumerate(arr):
            while stack and arr[stack[-1]] <= price:
                stack.pop()
            spans.append(i + 1 if not stack else i - stack[-1])
            stack.append(i)
        return spans
