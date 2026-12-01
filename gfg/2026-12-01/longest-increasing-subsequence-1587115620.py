from bisect import bisect_left


class Solution:
    def lis(self, arr):
        tails = []
        for x in arr:
            pos = bisect_left(tails, x)
            if pos == len(tails):
                tails.append(x)
            else:
                tails[pos] = x
        return len(tails)
