from collections import deque


class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        MOD = 10**9 + 7
        n = len(adj)

        # Topological order of the DAG (Kahn's algorithm)
        indegree = [0] * n
        for i in range(n):
            for j in adj[i]:
                indegree[j] += 1
        queue = deque(i for i in range(n) if indegree[i] == 0)
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for nxt in adj[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        # ways[x] = number of paths from u to x
        ways = [0] * n
        ways[u] = 1
        for node in order:
            if ways[node]:
                for nxt in adj[node]:
                    ways[nxt] = (ways[nxt] + ways[node]) % MOD
        return ways[v] % MOD
