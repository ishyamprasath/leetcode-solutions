class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        indegree = [0] * V
        for u in range(V):
            for v in adj[u]:
                indegree[v] += 1
        queue = [u for u in range(V) if indegree[u] == 0]
        visited = 0
        while queue:
            u = queue.pop()
            visited += 1
            for v in adj[u]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return visited != V
