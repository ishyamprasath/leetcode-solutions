from collections import deque


class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        INF = float('inf')
        best = INF

        # A self-loop is a cycle of length 1.
        for u in range(n):
            if u in adj[u]:
                return 1

        for src in range(n):
            dist = [-1] * n
            parent = [-1] * n
            dist[src] = 0
            queue = deque([src])
            while queue:
                u = queue.popleft()
                # Any cycle found deeper cannot beat the current best.
                if 2 * dist[u] + 1 >= best:
                    break
                skipped_parent = False
                for w in adj[u]:
                    if w == parent[u] and not skipped_parent:
                        skipped_parent = True  # the tree edge we came along
                        continue
                    if dist[w] == -1:
                        dist[w] = dist[u] + 1
                        parent[w] = u
                        queue.append(w)
                    else:
                        best = min(best, dist[u] + dist[w] + 1)
        return best if best != INF else -1
