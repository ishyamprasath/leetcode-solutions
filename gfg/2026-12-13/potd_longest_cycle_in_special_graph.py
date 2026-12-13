class Solution:
    def longestCycle(self, adj):
        n = len(adj)
        nxt = [row[0] if row else -1 for row in adj]
        visited = [False] * n
        best = -1
        for start in range(n):
            if visited[start]:
                continue
            # Walk the unique path from start, recording step index of each node.
            pos = {}
            node, step = start, 0
            while node != -1 and not visited[node]:
                visited[node] = True
                pos[node] = step
                step += 1
                node = nxt[node]
            # A cycle exists only if we came back to a node from this same walk.
            if node != -1 and node in pos:
                best = max(best, step - pos[node])
        return best
