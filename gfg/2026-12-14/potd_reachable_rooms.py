class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        # Kosaraju SCC (iterative). A room is reachable from all others iff its SCC
        # is the unique SCC with no outgoing edges in the condensation graph.
        adj = [[] for _ in range(n + 1)]
        radj = [[] for _ in range(n + 1)]
        for u, v in gates:
            adj[u].append(v)
            radj[v].append(u)

        # 1) order vertices by finish time
        visited = [False] * (n + 1)
        order = []
        for s in range(1, n + 1):
            if visited[s]:
                continue
            visited[s] = True
            stack = [(s, 0)]
            while stack:
                u, i = stack[-1]
                if i < len(adj[u]):
                    stack[-1] = (u, i + 1)
                    v = adj[u][i]
                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))
                else:
                    stack.pop()
                    order.append(u)

        # 2) assign components on the reversed graph
        comp = [-1] * (n + 1)
        c = 0
        for s in reversed(order):
            if comp[s] != -1:
                continue
            comp[s] = c
            stack = [s]
            while stack:
                u = stack.pop()
                for v in radj[u]:
                    if comp[v] == -1:
                        comp[v] = c
                        stack.append(v)
            c += 1

        # 3) find SCCs with zero out-degree
        has_out = [False] * c
        for u, v in gates:
            if comp[u] != comp[v]:
                has_out[comp[u]] = True
        sinks = [k for k in range(c) if not has_out[k]]
        if len(sinks) != 1:
            return 0
        sink = sinks[0]
        return sum(1 for u in range(1, n + 1) if comp[u] == sink)
