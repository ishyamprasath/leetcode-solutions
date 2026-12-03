# GFG 160: https://www.geeksforgeeks.org/problems/lfu-cache-1665050355/1
class LFUCache:
    def __init__(self, cap):
        self.cap = cap
        self.val = {}
        self.freq = {}
        self.groups = {}
        self.minf = 0
    def _bump(self, k):
        f = self.freq[k]
        del self.groups[f][k]
        if not self.groups[f]:
            del self.groups[f]
            if self.minf == f:
                self.minf += 1
        self.freq[k] = f + 1
        self.groups.setdefault(f + 1, {})[k] = 1
    def get(self, key):
        if key not in self.val:
            return -1
        self._bump(key)
        return self.val[key]
    def put(self, key, value):
        if self.cap <= 0:
            return
        if key in self.val:
            self.val[key] = value
            self._bump(key)
            return
        if len(self.val) >= self.cap:
            g = self.groups[self.minf]
            old = next(iter(g))
            del g[old]
            if not g:
                del self.groups[self.minf]
            del self.val[old]
            del self.freq[old]
        self.val[key] = value
        self.freq[key] = 1
        self.groups.setdefault(1, {})[key] = 1
        self.minf = 1
