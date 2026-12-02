class Solution:
    def isBipartite(self, adj):
        n = len(adj); c = [-1]*n
        for s in range(n):
            if c[s] != -1: continue
            c[s] = 0; st = [s]
            while st:
                u = st.pop()
                for v in adj[u]:
                    if c[v] == -1:
                        c[v] = c[u]^1; st.append(v)
                    elif c[v] == c[u]: return False
        return True
