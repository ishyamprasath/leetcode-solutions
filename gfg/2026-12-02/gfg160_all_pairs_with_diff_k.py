class Solution:
    def countPairs(self, arr, k):
        c = {}
        for x in arr: c[x] = c.get(x, 0) + 1
        if k == 0: return sum(v*(v-1)//2 for v in c.values())
        return sum(v * c.get(x+k, 0) for x, v in c.items())
