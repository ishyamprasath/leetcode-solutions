class Solution:
    def minDaysBloom(self, arr, k, m):
        if m * k > len(arr):
            return -1

        def can_make(day):
            bouquets = run = 0
            for bloom in arr:
                if bloom <= day:
                    run += 1
                    if run == k:
                        bouquets += 1
                        run = 0
                else:
                    run = 0
            return bouquets >= m

        lo, hi = min(arr), max(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_make(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
