from collections import deque


class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0
        dist = [-1] * len(adj)
        dist[u] = 0
        queue = deque([u])
        while queue:
            node = queue.popleft()
            for nxt in adj[node]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    if nxt == v:
                        return dist[nxt]
                    queue.append(nxt)
        return -1
