# GFG 160: https://www.geeksforgeeks.org/problems/course-schedule/1
from collections import deque
class Solution:
    def findOrder(self, n, pre):
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        for x, y in pre:
            adj[y].append(x)
            indeg[x] += 1
        q = deque(i for i in range(n) if indeg[i] == 0)
        order = []
        while q:
            u = q.popleft()
            order.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return order if len(order) == n else []

# bipartite-graph (saved code, as read from the editor)
class Solution:
    def isBipartite(self, adj):
        n = len(adj); c = [-1] * n
        for s in range(n):
            if c[s] != -1: continue
            c[s] = 0; st = [s]
            while st:
                u = st.pop()
                for v in adj[u]:
                    if c[v] == -1:
                        c[v] = c[u] ^ 1; st.append(v)
                    elif c[v] == c[u]: return False
        return True
