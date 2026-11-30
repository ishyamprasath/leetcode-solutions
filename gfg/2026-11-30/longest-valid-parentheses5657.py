class Solution:
    def maxLength(self, s):
        # Two passes counting open/close brackets
        best = 0
        open_count = close_count = 0
        for ch in s:
            if ch == '(':
                open_count += 1
            else:
                close_count += 1
            if open_count == close_count:
                best = max(best, 2 * close_count)
            elif close_count > open_count:
                open_count = close_count = 0
        open_count = close_count = 0
        for ch in reversed(s):
            if ch == '(':
                open_count += 1
            else:
                close_count += 1
            if open_count == close_count:
                best = max(best, 2 * open_count)
            elif open_count > close_count:
                open_count = close_count = 0
        return best
