class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        best = float("inf")
        for ls, ld in zip(landStartTime, landDuration):
            for ws, wd in zip(waterStartTime, waterDuration):
                land_first = max(ls + ld, ws) + wd
                water_first = max(ws + wd, ls) + ld
                best = min(best, land_first, water_first)
        return best
