class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        ends = [-1] * n
        for index, radius in enumerate(lights):
            if radius:
                start = max(0, index - radius)
                ends[start] = max(ends[start], min(n - 1, index + radius))
        covered = -1
        lamps = 0
        for index, end in enumerate(ends):
            covered = max(covered, end)
            if covered < index:
                lamps += 1
                covered = index + 2
        return lamps
