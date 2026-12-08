import heapq


class Solution:
    def primMST(self, adj):
        n = len(adj)
        visited = [False] * n
        heap = [(0, 0)]
        total = 0
        taken = 0
        while heap and taken < n:
            w, u = heapq.heappop(heap)
            if visited[u]:
                continue
            visited[u] = True
            total += w
            taken += 1
            for v, wt in adj[u]:
                if not visited[v]:
                    heapq.heappush(heap, (wt, v))
        return total
