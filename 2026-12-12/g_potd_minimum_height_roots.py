from collections import deque


class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        if n <= 2:
            return list(range(n))

        # Peel leaves layer by layer; the last one or two vertices are the centers.
        degree = [len(nbrs) for nbrs in adj]
        leaves = deque(v for v in range(n) if degree[v] <= 1)
        remaining = n
        while remaining > 2:
            for _ in range(len(leaves)):
                leaf = leaves.popleft()
                remaining -= 1
                for nxt in adj[leaf]:
                    degree[nxt] -= 1
                    if degree[nxt] == 1:
                        leaves.append(nxt)
        return sorted(leaves)
