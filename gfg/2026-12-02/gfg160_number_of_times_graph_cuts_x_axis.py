class Solution:
    def touchedXaxis(self, arr):
        p = 0; cnt = 0
        for x in arr:
            q = p + x
            if p*q < 0 or q == 0: cnt += 1
            p = q
        return cnt
