class Solution:
    def findAncestors(self, adj):
        n = len(adj)
        ancestors = [[] for _ in range(n)]
        for src in range(n):
            # Every vertex reachable from src has src as an ancestor.
            seen = [False] * n
            seen[src] = True
            stack = [src]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        ancestors[v].append(src)
                        stack.append(v)
        return ancestors
