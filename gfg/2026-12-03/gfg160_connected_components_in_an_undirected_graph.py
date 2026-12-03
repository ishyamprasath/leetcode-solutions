# GFG 160: https://www.geeksforgeeks.org/problems/connected-components-in-an-undirected-graph/1
class Solution:
    def getComponents(self, V, edges):
        adj = [[] for _ in range(V)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        seen = [False] * V
        res = []
        for s in range(V):
            if seen[s]:
                continue
            seen[s] = True
            comp = []
            st = [s]
            while st:
                u = st.pop()
                comp.append(u)
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        st.append(v)
            res.append(comp)
        return res
