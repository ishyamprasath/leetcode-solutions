from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)

        def farthest(start):
            dist = [-1] * n
            dist[start] = 0
            q = deque([start])
            far = start
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        far = v
                        q.append(v)
            return far, dist[far]

        # The graph is a tree: BFS to one endpoint, then BFS from there.
        end, _ = farthest(0)
        _, diameter = farthest(end)
        return diameter
