class Solution:
    def countSCC(self, adj):
        V = len(adj)
        # Pass 1: iterative DFS to record vertices by finish time
        visited = [False] * V
        order = []
        for start in range(V):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, 0)]
            while stack:
                u, idx = stack.pop()
                if idx < len(adj[u]):
                    stack.append((u, idx + 1))
                    v = adj[u][idx]
                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))
                else:
                    order.append(u)
        # Build the transposed graph
        radj = [[] for _ in range(V)]
        for u in range(V):
            for v in adj[u]:
                radj[v].append(u)
        # Pass 2: DFS on the transpose in reverse finish order
        seen = [False] * V
        count = 0
        for start in reversed(order):
            if seen[start]:
                continue
            count += 1
            seen[start] = True
            stack = [start]
            while stack:
                u = stack.pop()
                for v in radj[u]:
                    if not seen[v]:
                        seen[v] = True
                        stack.append(v)
        return count
