class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [0] * n
        order = sorted(range(n), key=lambda u: -len(adj[u]))

        def ok(u, c):
            return all(color[v] != c for v in adj[u])

        def solve(i):
            if i == n:
                return True
            u = order[i]
            for c in range(1, m + 1):
                if ok(u, c):
                    color[u] = c
                    if solve(i + 1):
                        return True
                    color[u] = 0
            return False

        return solve(0)
