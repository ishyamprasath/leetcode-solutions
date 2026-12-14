class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        positions = {}
        for i, x in enumerate(nums):
            positions.setdefault(x, []).append(i)
        best = -1
        for idx in positions.values():
            # For sorted i < j < k the distance is 2 * (k - i); use consecutive triples.
            for t in range(len(idx) - 2):
                d = 2 * (idx[t + 2] - idx[t])
                if best == -1 or d < best:
                    best = d
        return best
